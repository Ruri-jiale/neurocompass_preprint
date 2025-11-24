#!/usr/bin/env python3
"""
NeuroCompass v1 (5-subject) pipeline orchestrator.

This helper copies the canonical benchmark CSVs into the preprint workspace and
recomputes the summary statistics consumed by the manuscript. Re-run it whenever
the upstream benchmarks change to keep `results/v1_results` in sync.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path
from typing import Dict


REPO_ROOT = Path(__file__).resolve().parents[3]
PUSH_ROOT = REPO_ROOT / "push" / "neurocompass_preprint"
RESULTS_DIR = PUSH_ROOT / "results" / "v1_results"
FIGURE_DATA_JSON = RESULTS_DIR / "figure1_data.json"
DICE_JSON = RESULTS_DIR / "dice_metrics.json"
ANALYSIS_DIR = PUSH_ROOT / "analysis" / "v1"

SOURCE_FILES: Dict[str, Path] = {
    "dice": REPO_ROOT
    / "benchmarks"
    / "early_5_subjects"
    / "dice_evaluation"
    / "dice_evaluation_results.csv",
    "timing": REPO_ROOT
    / "benchmarks"
    / "early_5_subjects"
    / "unified_bet_benchmark_results.csv",
    "cpu_only": REPO_ROOT
    / "benchmarks"
    / "early_5_subjects"
    / "bet_symlink_test_neurocompass.csv",
}

DEST_FILES = {
    "dice": RESULTS_DIR / "dice_evaluation_results.csv",
    "timing": RESULTS_DIR / "unified_bet_benchmark_results.csv",
    "cpu_only": RESULTS_DIR / "bet_symlink_test_neurocompass.csv",
}


def copy_inputs() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    for key, src in SOURCE_FILES.items():
        dst = DEST_FILES[key]
        if not src.exists():
            raise FileNotFoundError(f"Source file missing: {src}")
        shutil.copy2(src, dst)
        print(f"[copy] {src.relative_to(REPO_ROOT)} → {dst.relative_to(REPO_ROOT)}")


def run_summary() -> None:
    script = ANALYSIS_DIR / "compute_summary_stats.py"
    if not script.exists():
        raise FileNotFoundError(f"Summary script missing: {script}")
    cmd = [
        sys.executable,
        str(script),
        "--dice-csv",
        str(DEST_FILES["dice"]),
        "--timing-csv",
        str(DEST_FILES["timing"]),
        "--cpu-only-csv",
        str(DEST_FILES["cpu_only"]),
        "--output",
        str(RESULTS_DIR / "summary_for_paper.json"),
    ]
    print(f"[run] {' '.join(cmd)}")
    subprocess.run(cmd, check=True)


def build_figure_data() -> None:
    builder = ANALYSIS_DIR / "build_figure1_data.py"
    if not builder.exists():
        raise FileNotFoundError(f"Figure data builder missing: {builder}")
    cmd = [
        sys.executable,
        str(builder),
        "--dice-csv",
        str(DEST_FILES["dice"]),
        "--timing-csv",
        str(DEST_FILES["timing"]),
        "--cpu-only-csv",
        str(DEST_FILES["cpu_only"]),
        "--output",
        str(FIGURE_DATA_JSON),
    ]
    print(f"[run] {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

def build_dice_json() -> None:
    exporter = ANALYSIS_DIR / "export_dice_json.py"
    if not exporter.exists():
        raise FileNotFoundError(f"Dice JSON exporter missing: {exporter}")
    cmd = [
        sys.executable,
        str(exporter),
        "--dice-csv",
        str(DEST_FILES["dice"]),
        "--output",
        str(DICE_JSON),
    ]
    print(f"[run] {' '.join(cmd)}")
    subprocess.run(cmd, check=True)


def main() -> None:
    copy_inputs()
    run_summary()
    build_figure_data()
    build_dice_json()
    print("v1 pipeline completed.")


if __name__ == "__main__":
    main()
