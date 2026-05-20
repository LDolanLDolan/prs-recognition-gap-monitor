"""Command-line runner for PRS Recognition Gap Monitor."""

import argparse
from pathlib import Path

from src.load_data import load_patient_data
from src.validate_input import validate_input
from src.metrics import run_core_analysis
from src.plots import create_all_plots
from src.report import write_markdown_report


def save_results(results, output_dir):
    """Save CSV and Excel outputs."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for name, table in results.items():
        table.to_csv(output_dir / f"{name}.csv", index=False)

    excel_path = output_dir / "prs_confidence_report.xlsx"
    with __import__("pandas").ExcelWriter(excel_path, engine="openpyxl") as writer:
        for name, table in results.items():
            sheet = name[:31]
            table.to_excel(writer, sheet_name=sheet, index=False)


def main():
    parser = argparse.ArgumentParser(description="Evaluate PRS confidence against disease status.")
    parser.add_argument("--input", required=True, help="Input CSV or Excel file.")
    parser.add_argument("--output", default="outputs", help="Output directory.")
    args = parser.parse_args()

    df = load_patient_data(args.input)
    validate_input(df)

    results = run_core_analysis(df)
    save_results(results, args.output)

    create_all_plots(results["cleaned_patient_results"], args.output)
    write_markdown_report(results, args.output)

    print(f"Analysis complete. Results written to: {args.output}")


if __name__ == "__main__":
    main()
