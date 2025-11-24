#!/usr/bin/env python3
"""
Generate canonical summary statistics for the NeuroCompass v1 (5-subject) study.

This script consolidates overlap metrics and timing measurements into a single
JSON artifact that serves as the "single source of truth" for manuscript figures
and tables. Running it after any re-analysis guarantees that the numbers cited
across README/figures/paper stay consistent.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from analysis.common.utils import read_csv, write_json, sha256_file  # type: ignore


@dataclass
class DistributionSummary:
    mean: float
    std: float
    median: float
    minimum: float
    maximum: float

    @classmethod
    def from_series(cls, series: pd.Series) -> "DistributionSummary":
        values = series.to_numpy(dtype=float)
        return cls(
            mean=float(np.mean(values)),
            std=float(np.std(values, ddof=1)),
            median=float(np.median(values)),
            minimum=float(np.min(values)),
            maximum=float(np.max(values)),
        )


def summarize_overlap_metrics(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
    metrics = {}
    columns = {
        "dice_coefficient": "dice",
        "jaccard_index": "jaccard",
        "volume_ratio": "volume_ratio",
        "HD95_mm": "hd95_mm",
        "ASSD_mm": "assd_mm",
    }
    for source_col, key in columns.items():
        if source_col not in df.columns:
            raise KeyError(f"Column '{source_col}' not found in Dice CSV.")
        metrics[key] = asdict(DistributionSummary.from_series(df[source_col]))
    return metrics


def summarize_timing(df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
    if "method" not in df.columns or "processing_time_s" not in df.columns:
        raise KeyError("Timing CSV must contain 'method' and 'processing_time_s'.")
    summaries: Dict[str, Dict[str, float]] = {}
    for method, group in df.groupby("method"):
        summaries[method] = asdict(
            DistributionSummary.from_series(group["processing_time_s"])
        )
    return summaries


def summarize_cpu_only(df: pd.DataFrame) -> Dict[str, float]:
    if "processing_time" not in df.columns:
        raise KeyError("CPU-only CSV must contain 'processing_time'.")
    summary = DistributionSummary.from_series(df["processing_time"])
    return asdict(summary)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create canonical summary statistics for the v1 NeuroCompass study."
    )
    parser.add_argument(
        "--dice-csv",
        required=True,
        type=Path,
        help="Path to dice_evaluation_results.csv containing overlap/boundary metrics.",
    )
    parser.add_argument(
        "--timing-csv",
        required=True,
        type=Path,
        help="Path to unified_bet_benchmark_results.csv with GPU vs FSL timings.",
    )
    parser.add_argument(
        "--cpu-only-csv",
        required=True,
        type=Path,
        help="Path to bet_symlink_test_neurocompass.csv (CPU-only runs).",
    )
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Destination path for the JSON summary.",
    )
    return parser


def main(args: argparse.Namespace) -> None:
    dice_df = read_csv(args.dice_csv)
    timing_df = read_csv(args.timing_csv)
    cpu_df = read_csv(args.cpu_only_csv)

    payload: Dict[str, Dict] = {
        "overlap_metrics": summarize_overlap_metrics(dice_df),
        "timing": summarize_timing(timing_df),
        "nc_cpu_only": summarize_cpu_only(cpu_df),
        "provenance": {
            "dice_csv": str(args.dice_csv),
            "dice_csv_sha256": sha256_file(args.dice_csv),
            "timing_csv": str(args.timing_csv),
            "timing_csv_sha256": sha256_file(args.timing_csv),
            "cpu_only_csv": str(args.cpu_only_csv),
            "cpu_only_csv_sha256": sha256_file(args.cpu_only_csv),
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        },
    }

    write_json(payload, args.output)
    print(f"Wrote summary statistics → {args.output}")


if __name__ == "__main__":
    main(build_parser().parse_args())
