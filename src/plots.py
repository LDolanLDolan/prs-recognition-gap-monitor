"""Plotting utilities."""

from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve


def plot_roc_curve(df, output_dir):
    """Save ROC curve."""
    output_dir = Path(output_dir)
    fpr, tpr, _ = roc_curve(df["disease_status"], df["prs_z"])

    plt.figure()
    plt.plot(fpr, tpr)
    plt.plot([0, 1], [0, 1], linestyle="--")
    plt.xlabel("False positive rate")
    plt.ylabel("True positive rate")
    plt.title("PRS ROC Curve")
    plt.tight_layout()
    plt.savefig(output_dir / "roc_curve.png", dpi=160)
    plt.close()


def plot_calibration(df, output_dir):
    """Save observed disease rate by PRS band."""
    output_dir = Path(output_dir)
    band_order = ["Low", "Average", "High", "Very high"]
    table = (
        df.groupby("prs_band", observed=True)["disease_status"]
        .mean()
        .reindex(band_order)
        .dropna()
    )

    plt.figure()
    plt.plot(table.index.astype(str), table.values, marker="o")
    plt.xlabel("PRS band")
    plt.ylabel("Observed disease rate")
    plt.title("Observed disease rate by PRS band")
    plt.tight_layout()
    plt.savefig(output_dir / "calibration_plot.png", dpi=160)
    plt.close()


def plot_score_distribution(df, output_dir):
    """Save score distribution by disease status."""
    output_dir = Path(output_dir)
    cases = df[df["disease_status"] == 1]["polygenic_score"]
    controls = df[df["disease_status"] == 0]["polygenic_score"]

    plt.figure()
    plt.hist(controls, alpha=0.6, label="No disease")
    plt.hist(cases, alpha=0.6, label="Disease")
    plt.xlabel("Polygenic score")
    plt.ylabel("Count")
    plt.title("PRS distribution by disease status")
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_dir / "prs_distribution_by_disease.png", dpi=160)
    plt.close()


def create_all_plots(df, output_dir):
    """Create all plots."""
    plot_roc_curve(df, output_dir)
    plot_calibration(df, output_dir)
    plot_score_distribution(df, output_dir)
