"""Shared paths, semantic color palette, and plotting styles for Car Sale Analysis."""

from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# Directory Paths (supports both foundational notebooks and Lab 7-8 scripts)
PROJECT_ROOT = Path(__file__).resolve().parents[1]
BASE_DIR = PROJECT_ROOT
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
PROCESSED_DATA_PATH = DATA_DIR / "final_destination.csv"
DATASET_PATH = PROCESSED_DATA_PATH if PROCESSED_DATA_PATH.exists() else PROCESSED_DATA_DIR / "cardekho_cleaned.csv"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
FIGURES_DIR = OUTPUTS_DIR / "figures"
LAB78_FIGURES_DIR = FIGURES_DIR / "lab7_8"
REPORTS_DIR = OUTPUTS_DIR / "reports"

SECTION_FIGURE_DIRS = {
    1: FIGURES_DIR / "01_dataset_viz",
    2: FIGURES_DIR / "02_descriptive_stats",
    3: FIGURES_DIR / "03_distributions",
    4: FIGURES_DIR / "04_correlations",
    5: FIGURES_DIR / "05_patterns",
    6: FIGURES_DIR / "06_summary",
}

# Unified Semantic Color Palette (Lab 7-8 Color Consistency)
PALETTE = {
    "navy": "#1E3A8A",        # Primary series / Manual transmission
    "steel": "#3B82F6",       # Secondary quantitative / Normal inliers
    "sky": "#93C5FD",         # Subtle bands / low-tier sequential
    "pale_blue": "#DBEAFE",   # Light highlight fill
    "orange": "#F97316",      # Automatic transmission / Median reference
    "amber": "#F59E0B",       # Moderate alert (skewness)
    "red": "#DC2626",         # Outliers / Heavy skew / Negative YoY drop
    "teal": "#0F766E",        # Positive / Mix-shift highlight / Sweet spot
    "slate": "#475569",       # Secondary text / neutral reference
    "muted_gray": "#CBD5E1",  # Subtle gridlines / borders
    "bg_white": "#FFFFFF",    # Clean figure background
    "text_dark": "#0F172A",   # High-contrast typography
}

TRANSMISSION_COLORS = {
    "Manual": PALETTE["navy"],
    "Automatic": PALETTE["orange"],
}

SEQUENTIAL_BLUES = ["#1E3A8A", "#2563EB", "#60A5FA", "#93C5FD"]


def setup_visualization_style():
    """Apply consistent, clutter-free styling across all Lab 7-8 charts."""
    sns.set_theme(style="whitegrid", font_scale=1.0)
    plt.rcParams.update({
        "figure.facecolor": PALETTE["bg_white"],
        "axes.facecolor": PALETTE["bg_white"],
        "axes.edgecolor": PALETTE["muted_gray"],
        "axes.linewidth": 0.9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "grid.color": "#E2E8F0",
        "grid.linewidth": 0.7,
        "grid.alpha": 0.85,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Arial"],
        "text.color": PALETTE["text_dark"],
        "axes.labelcolor": "#1E293B",
        "xtick.color": "#334155",
        "ytick.color": "#334155",
        "axes.titlesize": 12.5,
        "axes.titleweight": "bold",
        "axes.titlepad": 10,
        "axes.labelsize": 10.5,
        "axes.labelweight": "semibold",
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "legend.fontsize": 9.5,
        "legend.frameon": True,
        "legend.facecolor": "#FFFFFF",
        "legend.edgecolor": "#E2E8F0",
    })


setup_visualization_style()
