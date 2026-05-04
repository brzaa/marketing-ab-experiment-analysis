# Dashboard Summary

This is a lightweight dashboard specification for the campaign experiment. The notebook produces the same core metrics as tables and charts.

## KPI Cards

| Card | Definition |
| --- | --- |
| Users | Distinct users assigned to the experiment |
| Control conversion | `avg(converted)` for `test_group = 'psa'` |
| Treatment conversion | `avg(converted)` for `test_group = 'ad'` |
| Absolute lift | Treatment conversion minus control conversion |
| Relative lift | Absolute lift divided by control conversion |
| p-value | Two-proportion z-test p-value |
| SRM status | Pass/review based on chi-square goodness-of-fit |
| Decision | Ship, do not ship, or iterate |

## Views

Treatment/control comparison:

- Bar chart of conversion rate by `test_group`
- Error bars from the 95% CI where supported

Timing heatmap:

- Rows: `most_ads_day`
- Columns: `most_ads_hour`
- Values: conversion rate or user count

Exposure bucket chart:

- X-axis: `exposure_bucket`
- Y-axis: conversion rate
- Color: `test_group`

Trust panel:

- Observed users by group
- Expected users by group
- SRM chi-square statistic
- SRM p-value
- Data validation issue count

## Stakeholder Copy

The final dashboard should show the recommendation before the detailed charts. The supporting charts should explain why the recommendation was made, not replace the pre-registered decision rule.
