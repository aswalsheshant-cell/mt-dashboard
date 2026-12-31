# Pay-back formulas

Excel names below are inputs you fill. Margin is contribution as a share of the same
sales value you are measuring (NSV with NSV, MRP with MRP). Do not mix them.

## Break-even for a fixed spend (BA counter, display, listing fee)

```excel
Extra_Sales_Needed = IFERROR(Spend / Margin_Pct, "Not available")
```

Example with made-up numbers: spend 25,000 a month, margin 50% gives 50,000 extra
offtake a month. Compare with the measured extra offtake, not with total store offtake.

## Price change: how much volume can we afford to lose or must we gain?

`p` is the price change (+0.05 for a 5% rise). `m` is the margin today.

```excel
Breakeven_Volume_Change = IF(m + p <= 0, "Never breaks even", -p / (m + p))
```

A negative result is the volume you can lose. A positive result is the volume you must
gain.

## Price elasticity

Fit `ln(units) = a + e * ln(price)` on the same SKU and chain over time. `e` is the
elasticity.

```excel
e            = SLOPE(LN(Units_Range), LN(Price_Range))
R_Squared    = RSQ(LN(Units_Range), LN(Price_Range))
Volume_Change = (1 + p) ^ e - 1
```

Example: `e = -1.8` and a 5% rise gives -8.4% volume.

The price rise pays only if `Volume_Change` is above `Breakeven_Volume_Change`.

Do not use an elasticity when any of these is true. Say "not enough evidence" instead.

- Price barely moved in the period.
- Promo, festive season, stock-out or new listings moved with price and are not
  separated out.
- Fewer than about 20 periods. This is a working floor, not a company rule.
- The sign is positive, or the range around `e` crosses zero.

## Promo

Use the baseline order and ROI formulas in `docs/METRIC_REGISTRY.md`. They are not
repeated here so there is only one copy.
