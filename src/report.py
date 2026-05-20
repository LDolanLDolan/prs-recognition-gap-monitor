"""Report-writing utilities."""

from pathlib import Path


def write_markdown_report(results, output_dir):
    """Write a short Markdown report."""
    output_dir = Path(output_dir)
    metrics = results["model_metrics"].iloc[0]
    band_summary = results["prs_band_summary"]
    gaps = results["recognition_gap_flags"]

    report = f"""# PRS Confidence Report

## Summary

This report evaluates how a polygenic risk score aligns with observed disease status in the supplied cohort.

This is not a diagnostic report. It is intended for transparent research analysis and quality-checking.

## Core metrics

- Number of patients: {int(metrics["n_patients"])}
- Number of cases: {int(metrics["n_cases"])}
- Case rate: {metrics["case_rate"]:.3f}
- PRS-only AUC: {metrics["auc_prs_only"]:.3f}
- Mean PRS in cases: {metrics["mean_prs_cases"]:.3f}
- Mean PRS in controls: {metrics["mean_prs_controls"]:.3f}
- Odds ratio per 1 SD PRS: {metrics["odds_ratio_per_1sd_prs"]:.3f}

## PRS band summary

{band_summary.to_markdown(index=False)}

## Recognition gap flags

Number of flagged records: {len(gaps)}

These flags are not clinical conclusions. They identify cases where the PRS category and recorded disease status do not align in an obvious way.

## Interpretation note

A strong PRS analysis should consider discrimination, calibration, subgroup performance, disease definition, ancestry, missingness, and record-source quality.
"""

    (output_dir / "report.md").write_text(report, encoding="utf-8")
