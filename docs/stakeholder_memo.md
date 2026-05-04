# Stakeholder Memo

## Recommendation

Use the notebook output to select one of three decisions:

- **Ship** if the treatment clears the statistical, practical, confidence interval, and trust-check requirements.
- **Do not ship** if conversion declines with meaningful evidence or trust checks fail.
- **Iterate** if the result is positive but inconclusive or too small to justify launch.

## Business Interpretation

This experiment estimates whether a campaign or in-app placement increases activation compared with a PSA/control placement. In a fintech investment-platform context, the conversion metric should be read as a public-data proxy for first funding, first investment, or product activation.

## What To Report

| Metric | Meaning |
| --- | --- |
| Control conversion | Baseline activation rate for users seeing PSA/control |
| Treatment conversion | Activation rate for users seeing the campaign |
| Absolute lift | Percentage-point change in conversion |
| Relative lift | Percent improvement relative to control |
| 95% CI | Plausible range for absolute lift |
| p-value | Statistical evidence against no effect |
| SRM status | Whether assignment counts match the expected allocation |
| Decision | Ship, do not ship, or iterate |

## Caveats

- The public dataset does not include assignment logs or the production allocation configuration.
- The dataset does not include revenue, assets under management, KYC quality, retention, or long-term product outcomes.
- `total_ads` can help explain exposure patterns, but it may be post-assignment and should not be treated as a clean pre-treatment covariate.

## Next Steps

- Add revenue, retention, KYC, and funding-quality guardrails in a real fintech experiment.
- Monitor SRM and conversion daily during rollout.
- Build a follow-up test with a clean pre-treatment covariate if CUPED-style variance reduction is needed.
