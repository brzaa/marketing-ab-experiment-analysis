# Stakeholder Report Outline

## Executive Summary

Start with the recommendation:

- Ship
- Do not ship
- Iterate and retest

Include:

- Treatment and control conversion rates
- Absolute and relative lift
- Statistical significance
- Practical significance
- Trust check status
- Main caveat

## Experiment Context

- What changed: ad or in-app campaign placement versus PSA/control
- Who was included: users in the public marketing A/B dataset
- Randomization unit: user
- Primary metric: conversion
- Fintech interpretation: first funding, first investment, or activation

## Data Quality Checks

- Row count and schema
- One row per user
- Missing user IDs or assignment values
- Assignment values limited to `ad` and `psa`
- Conversion values are boolean-like
- SRM result using the intended unequal split when available

## Results

Primary metric:

- Control conversion rate
- Treatment conversion rate
- Absolute lift
- Relative lift
- 95% confidence interval
- z-statistic
- p-value

Exploratory views:

- Conversion by highest-exposure day
- Conversion by highest-exposure hour
- Conversion by exposure bucket
- CUPED-style sensitivity estimate

## Recommendation

Apply the pre-registered decision rule exactly.

Plain-language example:

The treatment should ship only if the conversion lift is positive, statistically significant, practically meaningful, and supported by clean trust checks. If any launch condition fails, the recommendation should be to iterate or not ship, depending on whether the evidence is inconclusive or negative.

## Limitations

- The public dataset does not include assignment logs.
- The true intended allocation is inferred from the public experiment description.
- The dataset does not include revenue, assets under management, retention, KYC status, or downstream investment quality.
- `total_ads` may be post-assignment exposure, so CUPED is a sensitivity analysis only.

## Next Steps

- Review instrumentation and assignment configuration before production launch.
- Add downstream fintech guardrails in a real investment-platform experiment.
- Build a recurring dashboard for assignment, conversion, SRM, and exposure metrics.
- Retest with a clean pre-treatment covariate if variance reduction is needed.
