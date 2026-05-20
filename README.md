# PRS Recognition Gap Monitor

**A transparent Python tool for evaluating polygenic risk score confidence against observed disease outcomes.**

Author:

## Overview

This repository provides a lightweight analysis workflow for comparing a patient-level polygenic risk score against observed disease status in a cohort dataset.

It is designed for research and portfolio demonstration use with cohort-style data, including UK Biobank-style datasets, but it uses synthetic example data so that the repository can be shared publicly.

The project does **not** diagnose disease and should not be used for clinical decision-making. Instead, it helps inspect:

- whether a polygenic score separates cases from controls
- whether disease rates rise across PRS risk bands
- whether the score appears calibrated against observed outcomes
- whether there are record-recognition gaps where genetic risk and recorded disease status do not align
- whether performance differs across subgroups such as sex, age group, or ancestry group

## What is a recognition gap?

In this project, a recognition gap is a cautious flag showing that the score category and recorded disease status do not align in an obvious way.

Examples include:

- high PRS but no disease recorded
- low PRS but disease recorded
- missing disease status
- missing PRS

These flags are **not clinical conclusions**. They simply identify cases that may need contextual review.

## Example input format

The minimum required columns are:

```csv
patient_id,polygenic_score,disease_status
P001,1.42,1
P002,-0.35,0
P003,2.10,1
```

Recommended optional columns:

```csv
age,sex,ancestry_group,clinical_risk_score
```

The included example file is:

```bash
data/example_input.csv
```

## Installation

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install requirements:

```bash
pip install -r requirements.txt
```

## Run the analysis

```bash
python run_analysis.py --input data/example_input.csv --output outputs
```

## Outputs

The tool creates:

```text
outputs/
├── cleaned_patient_results.csv
├── prs_band_summary.csv
├── subgroup_performance.csv
├── recognition_gap_flags.csv
├── model_metrics.csv
├── roc_curve.png
├── calibration_plot.png
├── prs_distribution_by_disease.png
├── prs_confidence_report.xlsx
└── report.md
```

## Main analyses

### 1. PRS performance

The workflow calculates:

- AUC
- number of patients
- number of cases
- case rate
- mean PRS in cases
- mean PRS in controls
- odds ratio per 1 standard deviation increase in PRS

### 2. Risk bands

Patients are grouped into PRS bands:

- Low: bottom 20%
- Average: 20–80%
- High: 80–95%
- Very high: top 5%

The tool then calculates observed disease rate in each band.

### 3. Subgroup analysis

Where columns are available, the workflow calculates performance by:

- sex
- ancestry group
- age group

### 4. Recognition gap flags

The project flags cases where recorded outcome and PRS band appear to diverge.

## Suggested UK Biobank-style use

For UK Biobank-style analysis, this tool would usually be run after creating a derived patient-level table containing:

- participant/sample ID
- polygenic score
- binary disease status
- age
- sex
- ancestry or genetic principal component grouping
- optional clinical risk score
- optional disease source flags, such as hospital episode, cancer registry, death registry, or primary care record

The public repository should use synthetic data only unless all governance and data-sharing requirements are satisfied.

## Disclaimer

This project is for research, education, and portfolio demonstration. It is not a diagnostic tool, medical device, or clinical decision support system.
