# Experiment Design

## 1. Background

Investment products depend on users reaching early activation moments: understanding the product, funding an account, making a first investment, and returning with confidence. A campaign or in-app placement can improve activation, but it should only be launched if the measured lift is trustworthy and practically meaningful.

This project uses Kaggle's Marketing A/B Testing dataset as a public proxy for a fintech campaign experiment. In the original dataset, users either saw an advertisement (`ad`) or a public service announcement placeholder (`psa`). In the fintech framing, `ad` represents a treatment campaign or in-app placement intended to increase product activation.

## 2. Product Question

Does the treatment campaign increase conversion compared with the PSA/control placement?

Fintech equivalent:

- Does a new investment campaign increase first funding, first investment, or product activation?
- Is the increase large enough to justify rollout?
- Are the data quality and assignment checks clean enough to trust the result?

## 3. Hypothesis

Null hypothesis:

The treatment campaign has no effect on conversion compared with control.

Alternative hypothesis:

The treatment campaign changes conversion compared with control.

For the business decision, the launch direction matters:

- Ship if treatment improves conversion with statistical significance, practical significance, a positive confidence interval lower bound, and clean trust checks.
- Do not ship if treatment reduces conversion or if trust checks fail.
- Iterate if the result is directionally positive but statistically inconclusive or practically too small.

## 4. Experiment Unit

Randomization unit: user.

Rationale:

User-level assignment avoids contaminating the same user across variants and matches how logged-in fintech app experiences are normally assigned.

## 5. Metrics

Primary metric:

- Conversion rate: percentage of assigned users who convert.

Fintech interpretation:

- First funding completion
- First investment completion
- Product activation event

Exploratory metrics:

- `total_ads`: exposure volume proxy
- `most_ads_day`: day with highest exposure
- `most_ads_hour`: hour with highest exposure

Guardrail and trust metrics:

- Sample ratio mismatch
- Duplicate user IDs
- Missing assignment
- Unexpected assignment values
- Invalid conversion values
- Invalid exposure or timing values

Production fintech guardrail examples:

- KYC failure rate
- Deposit failure rate
- Order cancellation rate
- Withdrawal initiation rate
- Support contact rate
- App crash or event ingestion anomalies

## 6. Pre-Registered Statistical Plan

Primary test:

- Two-proportion z-test comparing treatment conversion against control conversion.

Uncertainty reporting:

- Control conversion rate
- Treatment conversion rate
- Absolute conversion lift
- Relative conversion lift
- 95% confidence interval for absolute lift
- z-statistic and p-value

Decision settings:

- Alpha: `0.05`
- Practical threshold: `+1.0%` relative conversion lift
- SRM threshold: `0.001`, using the intended unequal `ad`/`psa` allocation when available

Decision rule:

- **Ship** only if absolute lift is positive, relative lift is at least `+1.0%`, p-value is below `0.05`, 95% CI lower bound is above `0`, and trust checks pass.
- **Do not ship** if lift is negative with meaningful evidence or trust checks fail.
- **Iterate** otherwise.

## 7. Data Validation

Before analyzing outcomes, validate:

- Required columns are present
- One row per user
- No missing user IDs
- No missing assignment values
- Assignment values are only `ad` and `psa`
- Conversion is boolean-like
- `total_ads` is numeric and non-negative
- `most_ads_day` is a valid day name
- `most_ads_hour` is between `0` and `23`

Sample Ratio Mismatch check:

- The public dataset uses a large treatment group and small control group.
- Use the documented or intended unequal allocation if available.
- If the intended allocation is unavailable, report the allocation pattern as a trust limitation instead of pretending the split should be 50/50.

## 8. Segmentation

Segment analysis is exploratory and should not override the primary decision rule.

Segments:

- Day with highest exposure
- Hour with highest exposure
- Exposure buckets from `total_ads`

Fintech equivalents:

- Product type: gold, mutual fund, crypto, or stock
- Acquisition channel
- New vs returning users
- Funded vs unfunded users
- Android vs iOS

## 9. CUPED Sensitivity Analysis

Run a CUPED-style adjusted estimate using `total_ads` as a covariate proxy.

Important limitation:

True CUPED should use pre-treatment covariates. `total_ads` may be post-assignment exposure and may be affected by treatment, so the adjusted estimate is a sensitivity analysis only. It is not the primary shipping metric.

## 10. Reporting

The final report should explain:

- Whether the treatment should ship, not ship, or be iterated
- What the conversion lift means in plain business language
- Whether the result is statistically significant
- Whether the result is practically meaningful
- Whether SRM and trust checks support the conclusion
- What limitations remain in the public dataset
