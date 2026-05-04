"""Statistical helpers for the marketing A/B experiment analysis."""

from __future__ import annotations

import math

import numpy as np
import pandas as pd
from scipy import stats


def two_proportion_result(
    df: pd.DataFrame,
    metric: str = "converted",
    variant_col: str = "test_group",
    control: str = "psa",
    treatment: str = "ad",
) -> dict[str, float]:
    """Compare a binary metric between control and treatment."""
    control_values = df.loc[df[variant_col] == control, metric].astype(int)
    treatment_values = df.loc[df[variant_col] == treatment, metric].astype(int)

    control_success = int(control_values.sum())
    treatment_success = int(treatment_values.sum())
    control_n = int(control_values.count())
    treatment_n = int(treatment_values.count())

    control_rate = control_success / control_n
    treatment_rate = treatment_success / treatment_n
    absolute_difference = treatment_rate - control_rate
    relative_lift = absolute_difference / control_rate if control_rate else math.nan

    pooled_rate = (treatment_success + control_success) / (treatment_n + control_n)
    z_standard_error = math.sqrt(
        pooled_rate * (1 - pooled_rate) * (1 / treatment_n + 1 / control_n)
    )
    statistic = absolute_difference / z_standard_error if z_standard_error else math.nan
    p_value = 2 * stats.norm.sf(abs(statistic)) if z_standard_error else math.nan

    ci_standard_error = math.sqrt(
        treatment_rate * (1 - treatment_rate) / treatment_n
        + control_rate * (1 - control_rate) / control_n
    )
    critical_value = stats.norm.ppf(0.975)
    ci_low = absolute_difference - critical_value * ci_standard_error
    ci_high = absolute_difference + critical_value * ci_standard_error

    return {
        "control_n": control_n,
        "treatment_n": treatment_n,
        "control_success": control_success,
        "treatment_success": treatment_success,
        "control_rate": control_rate,
        "treatment_rate": treatment_rate,
        "absolute_difference": absolute_difference,
        "relative_lift": relative_lift,
        "ci_low": float(ci_low),
        "ci_high": float(ci_high),
        "z_statistic": float(statistic),
        "p_value": float(p_value),
    }


def cuped_adjustment(
    df: pd.DataFrame,
    outcome_col: str = "converted",
    covariate_col: str = "total_ads",
    variant_col: str = "test_group",
    control: str = "psa",
    treatment: str = "ad",
    alpha: float = 0.05,
) -> dict[str, float]:
    """Run a CUPED-style sensitivity analysis using a numeric covariate proxy."""
    analysis = df[[variant_col, outcome_col, covariate_col]].dropna().copy()
    analysis[outcome_col] = analysis[outcome_col].astype(float)
    analysis[covariate_col] = analysis[covariate_col].astype(float)

    covariate_variance = float(np.var(analysis[covariate_col], ddof=1))
    theta = (
        float(np.cov(analysis[outcome_col], analysis[covariate_col], ddof=1)[0, 1])
        / covariate_variance
        if covariate_variance > 0
        else 0.0
    )

    covariate_mean = float(analysis[covariate_col].mean())
    analysis["cuped_outcome"] = (
        analysis[outcome_col] - theta * (analysis[covariate_col] - covariate_mean)
    )

    control_values = analysis.loc[analysis[variant_col] == control, "cuped_outcome"]
    treatment_values = analysis.loc[analysis[variant_col] == treatment, "cuped_outcome"]

    control_mean = float(control_values.mean())
    treatment_mean = float(treatment_values.mean())
    adjusted_difference = treatment_mean - control_mean
    relative_lift = adjusted_difference / control_mean if control_mean else math.nan

    control_var = float(control_values.var(ddof=1))
    treatment_var = float(treatment_values.var(ddof=1))
    control_n = int(control_values.count())
    treatment_n = int(treatment_values.count())
    standard_error = math.sqrt(control_var / control_n + treatment_var / treatment_n)

    if standard_error > 0:
        t_statistic = adjusted_difference / standard_error
        denominator = (
            (control_var / control_n) ** 2 / (control_n - 1)
            + (treatment_var / treatment_n) ** 2 / (treatment_n - 1)
        )
        degrees_of_freedom = (
            (control_var / control_n + treatment_var / treatment_n) ** 2 / denominator
            if denominator > 0
            else control_n + treatment_n - 2
        )
        critical_value = stats.t.ppf(1 - alpha / 2, degrees_of_freedom)
        p_value = 2 * stats.t.sf(abs(t_statistic), degrees_of_freedom)
        ci_low = adjusted_difference - critical_value * standard_error
        ci_high = adjusted_difference + critical_value * standard_error
    else:
        t_statistic = math.nan
        degrees_of_freedom = math.nan
        p_value = math.nan
        ci_low = adjusted_difference
        ci_high = adjusted_difference

    return {
        "theta": theta,
        "covariate_mean": covariate_mean,
        "control_n": control_n,
        "treatment_n": treatment_n,
        "adjusted_control_mean": control_mean,
        "adjusted_treatment_mean": treatment_mean,
        "adjusted_difference": float(adjusted_difference),
        "adjusted_relative_lift": float(relative_lift),
        "standard_error": float(standard_error),
        "degrees_of_freedom": float(degrees_of_freedom),
        "t_statistic": float(t_statistic),
        "p_value": float(p_value),
        "ci_low": float(ci_low),
        "ci_high": float(ci_high),
    }
