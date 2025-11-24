"""
Generic segmentation metrics shared across analysis scripts.
These functions operate purely on numpy arrays to avoid exposing core code.
"""
from __future__ import annotations

from typing import Tuple, Dict

import numpy as np
from scipy.ndimage import binary_erosion, distance_transform_edt, generate_binary_structure


def dice_coefficient(mask1: np.ndarray, mask2: np.ndarray) -> float:
    inter = np.logical_and(mask1, mask2).sum()
    total = mask1.sum() + mask2.sum()
    if total == 0:
        return 1.0
    return 2.0 * inter / total


def jaccard_index(mask1: np.ndarray, mask2: np.ndarray) -> float:
    inter = np.logical_and(mask1, mask2).sum()
    union = np.logical_or(mask1, mask2).sum()
    if union == 0:
        return 1.0
    return inter / union


def volume_stats(mask: np.ndarray, voxel_spacing: Tuple[float, float, float] = (1, 1, 1)) -> Dict[str, float]:
    voxels = int(mask.sum())
    spacing_mm3 = float(np.prod(voxel_spacing))
    return {"voxels": voxels, "volume_mm3": voxels * spacing_mm3}


def _surface_mask(mask: np.ndarray) -> np.ndarray:
    footprint = generate_binary_structure(mask.ndim, 1)
    eroded = binary_erosion(mask, structure=footprint, border_value=0)
    return mask ^ eroded


def _surface_distances(a: np.ndarray, b: np.ndarray, voxel_spacing: Tuple[float, float, float]) -> Tuple[np.ndarray, np.ndarray]:
    a = a.astype(bool)
    b = b.astype(bool)
    if not np.any(a):
        return np.array([0.0]), np.array([0.0])
    if not np.any(b):
        return np.array([0.0]), np.array([0.0])

    surface_a = _surface_mask(a)
    surface_b = _surface_mask(b)

    dt_b = distance_transform_edt(~surface_b, sampling=voxel_spacing)
    dt_a = distance_transform_edt(~surface_a, sampling=voxel_spacing)

    a_to_b = dt_b[surface_a]
    b_to_a = dt_a[surface_b]

    if a_to_b.size == 0:
        a_to_b = np.array([0.0])
    if b_to_a.size == 0:
        b_to_a = np.array([0.0])

    return a_to_b, b_to_a


def hausdorff_95(mask1: np.ndarray, mask2: np.ndarray, voxel_spacing: Tuple[float, float, float] = (1, 1, 1)) -> float:
    a_to_b, b_to_a = _surface_distances(mask1, mask2, voxel_spacing)
    combined = np.hstack([a_to_b, b_to_a])
    return float(np.percentile(combined, 95))


def average_surface_distance(mask1: np.ndarray, mask2: np.ndarray, voxel_spacing: Tuple[float, float, float] = (1, 1, 1)) -> float:
    a_to_b, b_to_a = _surface_distances(mask1, mask2, voxel_spacing)
    return float((a_to_b.mean() + b_to_a.mean()) / 2.0)
