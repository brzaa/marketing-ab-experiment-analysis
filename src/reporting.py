"""Formatting helpers for stakeholder-ready marketing experiment outputs."""

from __future__ import annotations

import pandas as pd


def format_percentage(value: float) -> str:
    """Format a decimal as a percentage with two decimal places."""
    return f"{value:.2%}"


def recommendation_from_result(
    absolute_difference: float,
    relative_lift: float,
    p_value: float,
    ci_low: float,
    trust_checks_passed: bool,
    alpha: float = 0.05,
    practical_relative_lift: float = 0.01,
) -> str:
    """Return the pre-registered ship, do-not-ship, or iterate decision."""
    if not trust_checks_passed:
        return "do_not_ship"

    if (
        absolute_difference > 0
        and relative_lift >= practical_relative_lift
        and p_value < alpha
        and ci_low > 0
    ):
        return "ship"

    if absolute_difference < 0 and p_value < alpha:
        return "do_not_ship"

    return "iterate"


def decision_reason(decision: str) -> str:
    """Return plain-language decision copy for stakeholder reporting."""
    reasons = {
        "ship": (
            "Treatment clears the statistical, practical, confidence interval, "
            "and trust-check requirements."
        ),
        "do_not_ship": (
            "Treatment should not be launched because the result is negative "
            "or the trust checks make the experiment unreliable."
        ),
        "iterate": (
            "Treatment does not clear every pre-registered launch condition; "
            "revise the campaign or run a cleaner follow-up test."
        ),
    }
    return reasons.get(decision, "Decision is unavailable.")


def final_summary_table(
    primary_result: dict[str, float],
    srm_result: dict[str, object],
    decision: str,
) -> pd.DataFrame:
    """Build a compact stakeholder summary table."""
    srm_status = "pass" if srm_result.get("passed") else "review"
    return pd.DataFrame(
        [
            {
                "metric": "conversion_rate",
                "control": primary_result["control_rate"],
                "treatment": primary_result["treatment_rate"],
                "absolute_lift": primary_result["absolute_difference"],
                "relative_lift": primary_result["relative_lift"],
                "ci_low": primary_result["ci_low"],
                "ci_high": primary_result["ci_high"],
                "p_value": primary_result["p_value"],
                "trust_check_status": srm_status,
                "decision": decision,
            }
        ]
    )
