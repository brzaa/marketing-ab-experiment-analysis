# Marketing A/B Experiment Analysis

Portfolio case study for a junior Data Analyst / Data Scientist I role at a fintech investment platform.

## Strategic Context

For an investment platform, growth is not only about bringing users into the app. The more important question is whether a user reaches a meaningful activation moment: funding an account, making a first investment, exploring a product with intent, or returning with enough trust to continue the journey.

This project frames Kaggle's Marketing A/B Testing dataset as a fintech investment-platform campaign decision. The treatment represents a marketing campaign or in-app placement designed to increase activation. The control represents a neutral baseline placement. The analysis answers a business question a product, marketing, or finance stakeholder would care about:

**Should we roll out this campaign because it creates real conversion lift, or should we iterate before exposing more users to it?**

## Why This Matters For A Fintech Business

Campaign performance in fintech has higher stakes than a simple click or visit metric. A campaign can look successful if it drives more exposure, but still be weak if it does not create trusted, high-quality activation. A good analyst should help the business avoid three common mistakes:

- Shipping a campaign because the top-line conversion rate moved, without checking whether the experiment was trustworthy.
- Overreacting to a statistically significant result that is too small to matter commercially.
- Ignoring uncertainty, segment risk, or data quality issues when presenting results to stakeholders.

This project is designed around those decision risks. It does not only ask whether treatment beat control; it asks whether the evidence is strong enough to support a launch decision.

## Business Framing

Public dataset mapping:

- Control: `psa`, a neutral public-service announcement placeholder
- Treatment: `ad`, the campaign advertisement
- User: the randomization unit
- Conversion: a proxy for first funding, first investment, or product activation
- Exposure: the number of campaign impressions a user received
- Timing: the day and hour when the user saw the most ads

Investment-platform interpretation:

- Control: existing neutral placement or baseline in-app surface
- Treatment: new campaign or in-app placement promoting activation
- Primary business outcome: activation conversion
- Strategic decision: ship, do not ship, or iterate

## Strategic Questions Answered

The analysis is structured around the questions a stakeholder would naturally ask before approving rollout:

- Did the campaign increase conversion versus the baseline?
- Is the lift large enough to matter, not just statistically detectable?
- Can we trust the experiment assignment and data quality?
- Are there timing or exposure patterns that suggest where the campaign works better?
- Does the result justify launch, or should the team revise the campaign and test again?

## Decision Framework

The project uses a pre-registered decision rule so the recommendation is not rewritten after seeing the result.

- **Ship** only if treatment lift is positive, relative lift is at least `+1.0%`, p-value is below `0.05`, the 95% confidence interval lower bound is above `0`, and trust checks pass.
- **Do not ship** if conversion lift is negative with meaningful evidence, or if trust checks fail.
- **Iterate** if the result is positive but inconclusive, underpowered, or too small to justify rollout.

This separates three ideas that are often mixed together: statistical significance, practical business value, and experiment trustworthiness.

## Stakeholder Outputs

The final analysis is packaged for decision-making, not just technical review:

- Executive recommendation: ship, do not ship, or iterate
- Conversion comparison between treatment and control
- Absolute and relative lift
- Confidence interval and p-value
- Sample ratio mismatch and data-quality checks
- Timing and exposure insights for follow-up campaign planning
- Plain-language caveats about what the public dataset cannot prove

## What This Demonstrates

This case study shows the type of judgment expected from an early-career analyst in a fintech environment:

- Turning an ambiguous campaign question into a clear business decision
- Defining success before analyzing results
- Checking data quality before making recommendations
- Communicating uncertainty in plain language
- Connecting experiment results to product, marketing, and finance decisions
- Knowing when not to ship, even when a result looks directionally positive

## Key Limitations

The dataset is useful for a public portfolio project, but it is not a full production fintech dataset. A real investment-platform experiment would also need:

- Revenue or assets-under-management impact
- First funding and first investment events
- KYC, deposit, withdrawal, and support guardrails
- Retention and long-term user quality
- Assignment logs and pre-experiment user history

Because of these limitations, this project treats conversion as an activation proxy and presents CUPED-style adjustment only as a sensitivity analysis.

## Main Artifacts

- `notebooks/01_marketing_ab_experiment_analysis.ipynb`: polished analysis notebook
- `docs/experiment_design.md`: pre-registered experiment design
- `docs/stakeholder_memo.md`: concise business recommendation template
- `docs/dashboard_summary.md`: dashboard-style stakeholder summary
- `sql/experiment_monitoring.sql`: campaign monitoring queries
- `sql/metric_definitions.sql`: user-level campaign metrics
- `dbt/`: warehouse modeling examples
- `src/`: reusable analysis helpers

## Dataset

Download the Kaggle dataset and place it here:

```text
data/raw/marketing_AB.csv
```

Dataset source:

[Kaggle - Marketing A/B Testing](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing)

The raw dataset is not committed to this repository.

## How To Run

1. Install dependencies from `requirements.txt`.
2. Download `marketing_AB.csv` from Kaggle into `data/raw/`.
3. Open and run `notebooks/01_marketing_ab_experiment_analysis.ipynb` from a clean kernel.
4. Review the final summary table and stakeholder recommendation.
