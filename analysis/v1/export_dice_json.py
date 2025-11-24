#!/usr/bin/env python3
"""
Convert v1 dice evaluation CSV to JSON for downstream consumption (no core code).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Dict, Any

# Allow running as a script without installing as a package
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from analysis.common.utils import read_csv, write_json, summarize_series, sha256_file  # type: ignore


def convert(dice_csv: Path) -> Dict[str, Any]:
    df = read_csv(dice_csv)
    payload: Dict[str, Any] = {
        "subjects": df.to_dict(orient="records"),
        "summary": {
            "dice": summarize_series(df["dice_coefficient"]),
            "jaccard": summarize_series(df["jaccard_index"]),
            "hd95_mm": summarize_series(df["HD95_mm"]),
            "assd_mm": summarize_series(df["ASSD_mm"]),
            "volume_ratio": summarize_series(df["volume_ratio"]),
        },
        "provenance": {
            "dice_csv": str(dice_csv),
            "dice_csv_sha256": sha256_file(dice_csv),
        },
    }
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Export v1 dice CSV to JSON.")
    parser.add_argument("--dice-csv", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    payload = convert(args.dice_csv)
    write_json(payload, args.output)
    print(f"Wrote dice JSON → {args.output}")


if __name__ == "__main__":
    main()
