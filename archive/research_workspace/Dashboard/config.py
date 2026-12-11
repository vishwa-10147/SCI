from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = PROJECT_ROOT / "ProcessedData"
FIGURES_DIR = PROJECT_ROOT / "Figures"
STATS_DIR = PROJECT_ROOT / "Statistics"
PAPER_ASSETS_DIR = PROJECT_ROOT / "PaperAssets"
DOCS_DIR = PROJECT_ROOT / "Docs"

APP_TITLE = "Adaptive Sensor Fusion Dashboard"
APP_SUBTITLE = "Visual research insights for sensor fusion, confidence metrics, adaptive weights, and EKF performance."
APP_DESCRIPTION = (
    "A professional Streamlit dashboard designed for conference demonstrations, journal supplements, "
    "final-year research presentations, and portfolio showcase."
)
PAGE_SECTIONS = [
    "Home",
    "Dataset Explorer",
    "Sensor Quality Metrics (SQM)",
    "Sensor Confidence Index (SCI)",
    "Adaptive Weight Estimation (AWE)",
    "Adaptive EKF",
    "Standard EKF",
    "Performance Comparison",
    "Statistical Analysis",
    "Publication Figures",
    "Paper Assets",
    "About",
]

LINKS = {
    "project": PROJECT_ROOT,
    "paper": PROJECT_ROOT / "2012031046 B POORNIMA THESIS REPORT.pdf",
    "readme": PROJECT_ROOT / "README.md",
}

COLORS = {
    "background": "#0B1120",
    "surface": "#111827",
    "card": "#14213D",
    "text": "#E2E8F0",
    "muted": "#94A3B8",
    "accent": "#38BDF8",
    "accent_soft": "rgba(56,189,248,0.12)",
    "border": "#334155",
}
