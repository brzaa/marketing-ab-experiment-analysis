"""Data validation helpers for the marketing A/B experiment analysis."""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy.stats import chisquare


REQUIRED_MARKETING_COLUMNS = {
    "user_id",
    "test_group",
    "converted",
    "total_ads",
    "most_ads_day",
    "most_ads_hour",
}

EXPECTED_GROUPS = {"ad", "psa"}
EXPECTED_DAYS = {
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
}


def normalize_marketing_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the Kaggle marketing dataset with analysis-friendly columns."""
    normalized = df.copy()
    normalized.columns = [
        column.strip().lower().replace(" ", "_").replace(".", "_")
        for column in normalized.columns
    ]

    index_columns = {"index", "unnamed:_0", "unnamed_0", "x", "no"}
    normalized = normalized.drop(
        columns=[column for column in normalized.columns if column in index_columns],
        errors="ignore",
    )

    rename_map = {
        "user_id": "user_id",
        "userid": "user_id",
        "user_id_": "user_id",
        "test_group": "test_group",
        "test_group_": "test_group",
        "total_ads": "total_ads",
        "most_ads_day": "most_ads_day",
        "most_ads_hour": "most_ads_hour",
    }
    normalized = normalized.rename(columns=rename_map)

    return normalized


def validate_marketing_ab(df: pd.DataFrame) -> list[str]:
    """Return human-readable data quality issues for the marketing A/B dataset."""
    issues: list[str] = []
    missing_columns = REQUIRED_MARKETING_COLUMNS.difference(df.columns)

    if missing_columns:
        issues.append(f"Missing expected columns: {sorted(missing_columns)}")
        return issues

    if df["user_id"].duplicated().any():
        issues.append("Duplicate user IDs found.")

    if df["user_id"].isna().any():
        issues.append("Missing user IDs found.")

    if df["test_group"].isna().any():
        issues.append("Missing experiment assignments found.")

    unexpected_groups = set(df["test_group"].dropna().unique()).difference(EXPECTED_GROUPS)
    if unexpected_groups:
        issues.append(f"Unexpected assignment values found: {sorted(unexpected_groups)}")

    if df["converted"].isna().any():
        issues.append("Missing conversion values found.")

    converted_values = set(df["converted"].dropna().unique())
    valid_converted_values = {True, False, 0, 1, "True", "False", "true", "false"}
    if not converted_values.issubset(valid_converted_values):
        issues.append(
            f"converted contains non-boolean values: {sorted(map(str, converted_values))}"
        )

    if not pd.api.types.is_numeric_dtype(df["total_ads"]):
        issues.append("total_ads must be numeric.")
    elif (df["total_ads"] < 0).any():
        issues.append("Negative ad exposure counts found.")

    unexpected_days = set(df["most_ads_day"].dropna().unique()).difference(EXPECTED_DAYS)
    if unexpected_days:
        issues.append(f"Unexpected most_ads_day values found: {sorted(unexpected_days)}")

    if not pd.api.types.is_numeric_dtype(df["most_ads_hour"]):
        issues.append("most_ads_hour must be numeric.")
    elif ((df["most_ads_hour"] < 0) | (df["most_ads_hour"] > 23)).any():
        issues.append("most_ads_hour contains values outside 0-23.")

    return issues


def sample_ratio_mismatch(
    assignments: pd.Series,
    expected_ratio: tuple[float, float] = (0.96, 0.04),
    labels: tuple[str, str] = ("ad", "psa"),
    alpha: float = 0.001,
) -> dict[str, object]:
    """Run a label-aware chi-square SRM check for a two-variant experiment."""
    if not math.isclose(sum(expected_ratio), 1.0):
        raise ValueError("expected_ratio must sum to 1.0.")

    observed = assignments.value_counts().reindex(labels, fill_value=0)
    total = observed.sum()
    expected = np.array([total * ratio for ratio in expected_ratio])
    statistic, p_value = chisquare(f_obs=observed.to_numpy(), f_exp=expected)

    observed_counts = {label: int(observed.loc[label]) for label in labels}
    expected_counts = {label: float(expected[index]) for index, label in enumerate(labels)}

    return {
        "labels": labels,
        "observed_counts": observed_counts,
        "expected_counts": expected_counts,
        "chi_square": float(statistic),
        "p_value": float(p_value),
        "alpha": alpha,
        "passed": bool(p_value >= alpha),
    }
