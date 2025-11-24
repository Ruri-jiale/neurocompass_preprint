"""
Public-facing API sketch for the forthcoming NeuroCompass v3 release.

The functions defined here document the expected signatures so integrators can
plan ahead while the actual implementation undergoes validation. Importing or
calling any of these will raise NotImplementedError until the embargo lifts.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional


@dataclass
class BrainExtractionResult:
    mask_path: Path
    intermediates: Optional[List[Path]] = None


def run_brain_extraction(
    input_image: Path,
    output_mask: Path,
    mode: str = "auto",
    device: str = "cuda",
    return_intermediates: bool = False,
) -> BrainExtractionResult:
    """
    High-level entry point for NeuroCompass (to be implemented in v3).

    Parameters
    ----------
    input_image : Path
        Absolute path to the T1-weighted MRI volume.
    output_mask : Path
        Destination path for the binary brain mask.
    mode : {"auto", "gpu", "cpu"}
        Execution strategy selection. "auto" picks GPU if available.
    device : str
        Device identifier (CUDA device name or CPU affinity string).
    return_intermediates : bool
        Request intermediate volumes (threshold maps, probability fields, etc.).
    """
    raise NotImplementedError(
        "NeuroCompass core is private until gold-standard validation (v3)."
    )
