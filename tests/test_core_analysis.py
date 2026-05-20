import pandas as pd

from src.validate_input import validate_input
from src.metrics import run_core_analysis


def test_core_analysis_runs():
    df = pd.DataFrame(
        {
            "patient_id": ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10"],
            "polygenic_score": [-1.2, -0.8, -0.5, 0.0, 0.2, 0.4, 0.8, 1.1, 1.5, 2.0],
            "disease_status": [0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
        }
    )

    assert validate_input(df)
    results = run_core_analysis(df)
    assert "model_metrics" in results
    assert "recognition_gap_flags" in results
