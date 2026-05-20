"""Core PRS analysis functions."""

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


def add_standardised_prs(df):
    """Add a standardised PRS column called prs_z."""
    df = df.copy()
    scaler = StandardScaler()
    df["prs_z"] = scaler.fit_transform(df[["polygenic_score"]])
    return df


def add_age_group(df):
    """Add broad age-group categories if age is present."""
    df = df.copy()
    if "age" in df.columns:
        df["age_group"] = pd.cut(
            df["age"],
            bins=[0, 49, 59, 69, 79, 120],
            labels=["<50", "50-59", "60-69", "70-79", "80+"],
            include_lowest=True,
        )
    return df


def calculate_model_metrics(df):
    """Calculate core model metrics for PRS against disease status."""
    y = df["disease_status"]
    score = df["prs_z"]

    auc = roc_auc_score(y, score)

    model = LogisticRegression()
    model.fit(df[["prs_z"]], y)

    beta = model.coef_[0][0]
    odds_ratio = float(np.exp(beta))

    cases = df[df["disease_status"] == 1]
    controls = df[df["disease_status"] == 0]

    metrics = {
        "n_patients": int(len(df)),
        "n_cases": int(y.sum()),
        "case_rate": float(y.mean()),
        "auc_prs_only": float(auc),
        "mean_prs_cases": float(cases["polygenic_score"].mean()),
        "mean_prs_controls": float(controls["polygenic_score"].mean()),
        "odds_ratio_per_1sd_prs": odds_ratio,
    }

    return pd.DataFrame([metrics])


def add_prs_bands(df):
    """Create percentile-based PRS bands."""
    df = df.copy()
    df["prs_band"] = pd.qcut(
        df["prs_z"],
        q=[0, 0.2, 0.8, 0.95, 1.0],
        labels=["Low", "Average", "High", "Very high"],
        duplicates="drop",
    )
    return df


def create_band_summary(df):
    """Summarise observed disease rate by PRS band."""
    return (
        df.groupby("prs_band", observed=True)
        .agg(
            n_patients=("patient_id", "count"),
            n_cases=("disease_status", "sum"),
            observed_disease_rate=("disease_status", "mean"),
            mean_prs_z=("prs_z", "mean"),
        )
        .reset_index()
    )


def add_recognition_gap_flags(df):
    """Flag possible mismatch patterns between PRS band and disease record."""
    df = df.copy()
    df["recognition_gap_flag"] = "No obvious gap"

    df.loc[
        df["disease_status"].isna(),
        "recognition_gap_flag",
    ] = "Missing disease status"

    df.loc[
        df["polygenic_score"].isna(),
        "recognition_gap_flag",
    ] = "Missing PRS"

    df.loc[
        (df["prs_band"].isin(["High", "Very high"])) & (df["disease_status"] == 0),
        "recognition_gap_flag",
    ] = "High PRS, no disease recorded"

    df.loc[
        (df["prs_band"] == "Low") & (df["disease_status"] == 1),
        "recognition_gap_flag",
    ] = "Low PRS, disease recorded"

    return df


def subgroup_performance(df, subgroup_column):
    """Calculate AUC and case rate for a subgroup column."""
    rows = []

    if subgroup_column not in df.columns:
        return pd.DataFrame()

    for group, sub in df.groupby(subgroup_column, observed=True):
        if len(sub) < 10 or sub["disease_status"].nunique() < 2:
            continue

        rows.append(
            {
                "subgroup_column": subgroup_column,
                "subgroup": str(group),
                "n_patients": int(len(sub)),
                "n_cases": int(sub["disease_status"].sum()),
                "case_rate": float(sub["disease_status"].mean()),
                "auc_prs_only": float(roc_auc_score(sub["disease_status"], sub["prs_z"])),
            }
        )

    return pd.DataFrame(rows)


def run_core_analysis(df):
    """Run all core analyses and return result tables."""
    df = add_standardised_prs(df)
    df = add_age_group(df)
    df = add_prs_bands(df)
    df = add_recognition_gap_flags(df)

    metrics = calculate_model_metrics(df)
    band_summary = create_band_summary(df)

    subgroup_tables = []
    for col in ["sex", "ancestry_group", "age_group"]:
        table = subgroup_performance(df, col)
        if not table.empty:
            subgroup_tables.append(table)

    if subgroup_tables:
        subgroups = pd.concat(subgroup_tables, ignore_index=True)
    else:
        subgroups = pd.DataFrame()

    gaps = df[df["recognition_gap_flag"] != "No obvious gap"].copy()

    return {
        "cleaned_patient_results": df,
        "model_metrics": metrics,
        "prs_band_summary": band_summary,
        "subgroup_performance": subgroups,
        "recognition_gap_flags": gaps,
    }
