# Is the change real?

Ask these before choosing any test.

1. Same stores, same SKUs, same number of days on both sides?
2. Is there a season or festive shift between the two periods?
3. Were any stores out of stock?
4. Is there a similar group that did not get the change? Compare the two movements:
   `effect = (test_after - test_before) - (control_after - control_before)`

Then, if a test is still useful:

| Question | Data looks normal | Data is skewed or has outliers |
|---|---|---|
| Same stores, before vs after | Paired t-test | Wilcoxon signed-rank |
| Test stores vs other stores | Two-sample t-test (Welch) | Mann-Whitney U |
| Three or more groups | ANOVA | Kruskal-Wallis |
| Two yes/no attributes | Chi-square | Fisher exact (small counts) |

Excel, paired and two-sample:

```excel
=T.TEST(Before_Range, After_Range, 2, 1)
=T.TEST(Test_Range, Control_Range, 2, 3)
```

Report the size of the change in rupees or percent first, then the p-value and the store
count. A small p-value does not make a tiny change worth acting on, and it does not show
the cause.
