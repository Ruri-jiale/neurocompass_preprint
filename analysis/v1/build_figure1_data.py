#!/usr/bin/env python3
"""
Assemble per-subject data for Figure 1 directly from v1 benchmark CSVs.
Outputs a JSON payload consumed by create_v1_figure1.py so figures are fully
data-driven and synchronized with the manuscript stats.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List

import sys
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from analysis.common.utils import read_csv, write_json, sha256_file, summarize_series  # type: ignore
import pandas as pd


def load_inputs(dice_csv: Path, timing_csv: Path, cpu_only_csv: Path) -> Dict[str, pd.DataFrame]:
    return {
        "dice": read_csv(dice_csv),
        "timing": read_csv(timing_csv),
        "cpu_only": read_csv(cpu_only_csv),
    }


def extract_per_subject(dice_df: pd.DataFrame) -> List[Dict]:
    rows = []
    for _, row in dice_df.iterrows():
        rows.append(
            {
                "subject": row["subject"],
                "dice": float(row["dice_coefficient"]),
                "hd95_mm": float(row["HD95_mm"]),
                "assd_mm": float(row["ASSD_mm"]),
                "volume_ratio": float(row["volume_ratio"]),
            }
        )
    return rows


def extract_timing(timing_df: pd.DataFrame, cpu_only_df: pd.DataFrame) -> Dict[str, Dict[str, float]]:
    # GPU and FSL timings from unified_bet_benchmark_results.csv
    gpu = timing_df[timing_df["method"] == "NeuroCompass_GPU"].set_index("subject")[
        "processing_time_s"
    ]
    fsl = timing_df[timing_df["method"] == "FSL_BET_CPU"].set_index("subject")[
        "processing_time_s"
    ]
    # CPU-only timings from symlink test (per subject)
    cpu = cpu_only_df.set_index("subject")["processing_time"]
    timing = {}
    for subject in gpu.index:
        timing[subject] = {
            "nc_gpu_time_s": float(gpu.loc[subject]),
            "fsl_cpu_time_s": float(fsl.loc[subject]),
            "nc_cpu_time_s": float(cpu.loc[subject]),
        }
    return timing


def merge(dice_rows: List[Dict], timing: Dict[str, Dict[str, float]]) -> List[Dict]:
    merged = []
    for row in dice_rows:
        subj = row["subject"]
        merged.append({**row, **timing.get(subj, {})})
    return merged


def build_payload(dice_csv: Path, timing_csv: Path, cpu_only_csv: Path) -> Dict:
    inputs = load_inputs(dice_csv, timing_csv, cpu_only_csv)
    dice_rows = extract_per_subject(inputs["dice"])
    timing = extract_timing(inputs["timing"], inputs["cpu_only"])
    data = merge(dice_rows, timing)
    payload = {
        "subjects": data,
        "summary": {
            "dice": summarize_series(inputs["dice"]["dice_coefficient"]),
            "hd95_mm": summarize_series(inputs["dice"]["HD95_mm"]),
            "assd_mm": summarize_series(inputs["dice"]["ASSD_mm"]),
            "volume_ratio": summarize_series(inputs["dice"]["volume_ratio"]),
        },
        "sources": {
            "dice_csv": str(dice_csv),
            "dice_csv_sha256": sha256_file(dice_csv),
            "timing_csv": str(timing_csv),
            "timing_csv_sha256": sha256_file(timing_csv),
            "cpu_only_csv": str(cpu_only_csv),
            "cpu_only_csv_sha256": sha256_file(cpu_only_csv),
        },
    }
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build JSON data for Figure 1 from v1 benchmark CSVs."
    )
    parser.add_argument("--dice-csv", required=True, type=Path)
    parser.add_argument("--timing-csv", required=True, type=Path)
    parser.add_argument("--cpu-only-csv", required=True, type=Path)
    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Destination JSON file for figure inputs.",
    )
    args = parser.parse_args()

    payload = build_payload(args.dice_csv, args.timing_csv, args.cpu_only_csv)
    write_json(payload, args.output)
    print(f"Wrote Figure 1 data JSON → {args.output}")


if __name__ == "__main__":
    main()
