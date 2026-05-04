# dbt-Style Model Examples

These files are illustrative dbt models for a BigQuery analytics workflow. They are not a full dbt project, but they show how the Kaggle CSV could be modeled in a warehouse before analysis.

Model flow:

```text
raw.marketing_ab
    -> stg_marketing_ab_events
    -> mart_campaign_experiment_user
    -> mart_campaign_experiment_monitoring
```

The examples include basic tests for unique users, non-null assignments, and accepted group values.
