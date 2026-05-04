# Data Directory

Place downloaded datasets here.

Expected layout:

```text
data/
├── raw/
│   └── marketing_AB.csv
└── processed/
    └── campaign_experiment_metrics.csv
```

Primary dataset:

[Kaggle - Marketing A/B Testing](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing)

Expected raw columns:

- `user id`
- `test group`
- `converted`
- `total ads`
- `most ads day`
- `most ads hour`

The raw CSV should not be committed to the repository.
