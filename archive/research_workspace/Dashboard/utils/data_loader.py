import pandas as pd
from pathlib import Path
from typing import Dict
from config import DATA_DIR, FIGURES_DIR, STATS_DIR, PAPER_ASSETS_DIR


def load_csv(path: Path, **kwargs) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_csv(path, **kwargs)
    except Exception:
        return pd.DataFrame()


def load_datasets() -> Dict[str, pd.DataFrame]:
    return {
        "gps_imu_processed": load_csv(DATA_DIR / "gps_imu_processed.csv"),
        "gps_imu_raw": load_csv(DATA_DIR / "gps_imu_raw.csv"),
        "sensor_confidence": load_csv(DATA_DIR / "sensor_confidence.csv"),
        "sensor_quality": load_csv(DATA_DIR / "sensor_quality.csv"),
        "sensor_quality_metrics": load_csv(DATA_DIR / "sensor_quality_metrics.csv"),
        "adaptive_sensor_weights": load_csv(DATA_DIR / "adaptive_sensor_weights.csv"),
        "standard_ekf": load_csv(DATA_DIR / "standard_ekf.csv"),
        "adaptive_ekf": load_csv(DATA_DIR / "fused_vehicle_state.csv"),
        "performance_evaluation": load_csv(DATA_DIR / "performance_evaluation.csv"),
        "publication_comparison": load_csv(FIGURES_DIR / "Publication_Comparison_Table.csv"),
        "paired_ttest": load_csv(STATS_DIR / "Paired_TTest.csv"),
        "confidence_interval": load_csv(STATS_DIR / "Confidence_Interval.csv"),
        "improvement_summary": load_csv(STATS_DIR / "Improvement.csv"),
        "publication_summary": load_csv(STATS_DIR / "Summary.csv"),
        "algorithm_steps": load_csv(PAPER_ASSETS_DIR / "Algorithm_Steps.csv"),
        "equation_list": load_csv(PAPER_ASSETS_DIR / "Equation_List.csv"),
        "figure_captions": load_csv(PAPER_ASSETS_DIR / "Figure_Captions.csv"),
    }


def load_figure_paths() -> Dict[str, str]:
    figures = {
        "trajectory_comparison": str(FIGURES_DIR / "Figure1_Trajectory_Comparison.png"),
        "position_error": str(FIGURES_DIR / "Figure2_Position_Error.png"),
        "velocity_error": str(FIGURES_DIR / "Figure3_Velocity_Error.png"),
        "heading_error": str(FIGURES_DIR / "Figure4_Heading_Error.png"),
        "confidence_distribution": str(FIGURES_DIR / "Figure16_Confidence_Distribution.png"),
        "weight_distribution": str(FIGURES_DIR / "Figure15_Weight_Distribution.png"),
    }
    return {k: v for k, v in figures.items() if Path(v).exists()}
