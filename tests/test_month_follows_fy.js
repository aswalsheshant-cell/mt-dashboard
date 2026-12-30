// Month dropdown must follow the selected FY (THE ONE FY RULE): only months that
// really have data for that FY are offered, and a selected month the FY does not
// have is dropped. Expectations are worked out from the loaded data (detail
// records), never typed -- so the test keeps passing as Oct, Nov ... Mar arrive,
// and when FY28 starts.
// Needs the dashboard served at 127.0.0.1:$SWEEP_PORT (default 8899).
const { launchChromium } = require('./browser_launch');

(async () => {
  const b = await launchChromium();
  const pg = await b.newPage();
  const errs = [];
  pg.on('pageerror', e => errs.push('PAGEERROR: ' + e.message));
  await pg.goto(`http://127.0.0.1:${process.env.SWEEP_PORT || 8899}/index.html`, { waitUntil: 'load' });
  await pg.waitForFunction(() => typeof D !== 'undefined' && typeof optsFor === 'function' && typeof monthsByFY === 'function', { timeout: 30000 });

  let pass = 0, fail = 0, skip = 0;
  const check = (n, c, d) => { if (c) { pass++; console.log('  PASS ' + n); } else { fail++; console.log('  FAIL ' + n + (d !== undefined ? ' -- ' + JSON.stringify(d) : '')); } };
  const skipped = n => { skip++; console.log('  SKIP ' + n); };
  const m3 = a => a.map(x => String(x).slice(0, 3).toLowerCase());

  const r = await pg.evaluate(() => {
    const out = {};
    const k3 = s => String(s).slice(0, 3).toLowerCase();
    const sel = (fy, months) => { F.FY = fy; F.Month = months || []; onFilterChange(); };

    // independent truth: months present in the detail records, per FY
    const rec = {};
    REC.forEach(x => { if (x.FY && x.Month) (rec[x.FY] = rec[x.FY] || new Set()).add(k3(x.Month)); });
    out.rec = Object.fromEntries(Object.entries(rec).map(([k, v]) => [k, [...v]]));
    out.allRecMonths = [...new Set(REC.map(x => k3(x.Month)).filter(Boolean))];

    sel([]);                              out.none = optsFor('Month');
    out.perFY = {};
    FY_ALL.forEach(t => { sel([t]); out.perFY[t] = optsFor('Month'); });
    out.fyAll = FY_ALL.slice();
    // independent truth 2: every month with data for an FY, from ALL blocks (records,
    // offtake months_<fy>, article-level FY27+ months_canon, pre-aggregated primary)
    out.backed = {};
    FY_ALL.forEach(t => {
      const s = new Set(out.rec[t] || []);
      ((D.offtake || {})['months_' + t.toLowerCase()] || []).forEach(l => s.add(k3(l)));
      ((FYX[t] && FYX[t].months_canon) || []).forEach(l => s.add(k3(l)));
      if (D.primary && Array.isArray(D.primary['monthly_' + t.toLowerCase()])) (D.primary.month_labels || []).forEach(l => s.add(k3(l)));
      out.backed[t] = [...s];
    });
    out.order = MORDER.slice();

    // union of two FYs
    const two = FY_ALL.filter(t => out.perFY[t].length).slice(-2);
    out.two = two;
    if (two.length === 2) { sel(two); out.both = optsFor('Month'); }

    // keep / drop: pick an FY that lacks some month (e.g. an FY still in progress)
    const lacking = FY_ALL.find(t => out.perFY[t].length && out.perFY[t].length < MORDER.length);
    out.lacking = lacking || null;
    if (lacking) {
      const have = out.perFY[lacking];
      const missing = MORDER.find(x => !have.map(k3).includes(k3(x)));
      out.missing = missing;
      out.valid = have[0];
      sel([lacking], [have[0]]);          out.kept = F.Month.slice();
      sel([lacking]); F.Month = [missing, have[0]]; onFilterChange();
      out.pruned = F.Month.slice();
    }
    sel(['FY99']);                        out.unknownFy = optsFor('Month');
    sel([]);
    return out;
  });

  check('no FY selected -> every month that exists in the records is offered',
    r.allRecMonths.every(x => m3(r.none).includes(x)), { rec: r.allRecMonths, opts: r.none });

  // every FY: every record month for that FY is offered; list is in FY order, no duplicates
  r.fyAll.forEach(t => {
    const opts = r.perFY[t], recM = r.rec[t] || [];
    check(`${t}: every month in its records is offered`, recM.every(x => m3(opts).includes(x)), { rec: recM, opts });
    check(`${t}: no month is offered that has no data for it`,
      opts.every(x => r.backed[t].includes(String(x).slice(0, 3).toLowerCase())), { opts, backed: r.backed[t] });
    const idx = opts.map(x => r.order.findIndex(o => o.slice(0, 3).toLowerCase() === String(x).slice(0, 3).toLowerCase()));
    check(`${t}: months are in FY order, no duplicates`,
      new Set(m3(opts)).size === opts.length && idx.every((v, i) => v >= 0 && (i === 0 || v > idx[i - 1])), opts);
  });

  if (r.both) {
    const u = new Set([...r.perFY[r.two[0]], ...r.perFY[r.two[1]]].map(x => String(x).slice(0, 3).toLowerCase()));
    check(`${r.two.join('+')} -> union of the two`, r.both.length === u.size, { both: r.both, expected: [...u] });
  }

  if (r.lacking) {
    check(`${r.lacking}: a month it has is kept`, r.kept.length === 1 && r.kept[0] === r.valid, r.kept);
    check(`${r.lacking}: a month it does not have (${r.missing}) is dropped, the valid one kept`,
      JSON.stringify(r.pruned) === JSON.stringify([r.valid]), r.pruned);
  } else {
    skipped('every FY is complete (12 months) -> no missing month to drop');
  }

  check('FY with no data -> empty list (no invented months)', r.unknownFy.length === 0, r.unknownFy);
  check('no JS errors', errs.length === 0, errs);

  console.log(`\n  month-follows-fy tests: ${pass} passed, ${fail} failed, ${skip} skipped`);
  await b.close();
  process.exit(fail || errs.length ? 1 : 0);
})();
