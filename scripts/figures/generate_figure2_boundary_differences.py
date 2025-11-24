#!/usr/bin/env python3
"""
Generate Figure 2: Boundary discrepancies visualization for sub-001 (maximum HD95 case)
Shows spatial distribution of disagreements between NeuroCompass and FSL BET masks

Usage:
    python generate_figure2_boundary_differences.py

Dependencies:
    - nibabel
    - numpy
    - matplotlib
    - scipy
    - skimage
"""

import os
import sys
import numpy as np
import nibabel as nib
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from scipy import ndimage
from skimage import measure
from pathlib import Path
import argparse


def load_mask(mask_path: Path) -> tuple:
    """Load NIfTI mask and return data array with affine matrix"""
    if not mask_path.exists():
        raise FileNotFoundError(f"Mask file not found: {mask_path}")

    nii = nib.load(str(mask_path))
    return nii.get_fdata(), nii.affine, nii.header


def compute_surface_distance_map(mask1: np.ndarray, mask2: np.ndarray,
                                voxel_spacing: tuple = (1.0, 1.0, 1.0)) -> np.ndarray:
    """
    Compute surface distance map between two binary masks
    Returns: distance map highlighting disagreement regions
    """
    # Create binary masks
    mask1_bin = (mask1 > 0.5).astype(np.uint8)
    mask2_bin = (mask2 > 0.5).astype(np.uint8)

    # Find surface voxels (edge detection)
    struct = ndimage.generate_binary_structure(3, 1)  # 6-connectivity
    surface1 = mask1_bin & ~ndimage.binary_erosion(mask1_bin, structure=struct)
    surface2 = mask2_bin & ~ndimage.binary_erosion(mask2_bin, structure=struct)

    # Compute distance transforms
    dist_to_surface1 = ndimage.distance_transform_edt(~surface1, sampling=voxel_spacing)
    dist_to_surface2 = ndimage.distance_transform_edt(~surface2, sampling=voxel_spacing)

    # Surface distance from mask1 to mask2
    surface1_to_mask2_dist = np.zeros_like(mask1)
    surface1_coords = np.where(surface1)
    if len(surface1_coords[0]) > 0:
        surface1_to_mask2_dist[surface1_coords] = dist_to_surface2[surface1_coords]

    # Surface distance from mask2 to mask1
    surface2_to_mask1_dist = np.zeros_like(mask2)
    surface2_coords = np.where(surface2)
    if len(surface2_coords[0]) > 0:
        surface2_to_mask1_dist[surface2_coords] = dist_to_surface1[surface2_coords]

    # Combine distances (symmetric)
    combined_distance = np.maximum(surface1_to_mask2_dist, surface2_to_mask1_dist)

    return combined_distance, surface1, surface2


def create_disagreement_visualization(neurocompass_mask: np.ndarray,
                                    fsl_mask: np.ndarray,
                                    distance_map: np.ndarray,
                                    voxel_spacing: tuple = (1.0, 1.0, 1.0)) -> tuple:
    """Create visualization showing mask overlaps and disagreements"""

    # Create agreement/disagreement map
    nc_bin = (neurocompass_mask > 0.5).astype(np.uint8)
    fsl_bin = (fsl_mask > 0.5).astype(np.uint8)

    # Create composite visualization map
    # 0: Background
    # 1: Agreement (both masks)
    # 2: NeuroCompass only
    # 3: FSL only
    # 4: High disagreement regions (distance > threshold)

    agreement_map = np.zeros_like(nc_bin, dtype=np.uint8)

    # Both masks present (agreement)
    agreement_map[np.logical_and(nc_bin == 1, fsl_bin == 1)] = 1

    # NeuroCompass only
    agreement_map[np.logical_and(nc_bin == 1, fsl_bin == 0)] = 2

    # FSL only
    agreement_map[np.logical_and(nc_bin == 0, fsl_bin == 1)] = 3

    # High disagreement regions (distance > 10mm)
    high_disagreement = distance_map > 10.0
    agreement_map[high_disagreement] = 4

    return agreement_map


def select_representative_slices(mask_data: np.ndarray, n_slices: int = 3) -> list:
    """Select representative slices with good brain coverage"""

    # Find slices with substantial brain content
    slice_coverage = []
    for z in range(mask_data.shape[2]):
        brain_voxels = np.sum(mask_data[:, :, z] > 0.5)
        slice_coverage.append((z, brain_voxels))

    # Sort by brain coverage and select representative slices
    slice_coverage.sort(key=lambda x: x[1], reverse=True)

    # Select slices from different regions (anterior, central, posterior)
    total_slices = mask_data.shape[2]
    selected_slices = []

    if n_slices >= 3:
        # Anterior region (first third)
        anterior_slices = [s for s in slice_coverage if s[0] < total_slices // 3]
        if anterior_slices:
            selected_slices.append(anterior_slices[0][0])

        # Central region (middle third)
        central_slices = [s for s in slice_coverage
                         if total_slices // 3 <= s[0] < 2 * total_slices // 3]
        if central_slices:
            selected_slices.append(central_slices[0][0])

        # Posterior region (last third)
        posterior_slices = [s for s in slice_coverage if s[0] >= 2 * total_slices // 3]
        if posterior_slices:
            selected_slices.append(posterior_slices[0][0])

    # If we need more slices or couldn't find good representatives
    while len(selected_slices) < n_slices:
        for z, _ in slice_coverage:
            if z not in selected_slices:
                selected_slices.append(z)
                break
        else:
            break

    return sorted(selected_slices[:n_slices])


def create_figure2(data_dir: Path, output_dir: Path, subject_id: str = "sub-001"):
    """Generate Figure 2 showing boundary discrepancies for maximum HD95 case"""

    print(f"Generating Figure 2 for {subject_id} (maximum HD95 case)...")

    # Define file paths
    nc_mask_path = data_dir / "masks" / f"{subject_id}_bet_mask.nii.gz"
    fsl_mask_path = data_dir / "fsl_bet_results" / f"{subject_id}_fsl_bet_mask.nii.gz"

    # Alternative paths if direct paths don't exist
    if not nc_mask_path.exists():
        nc_mask_path = data_dir / f"{subject_id}_bet_mask.nii.gz"
    if not fsl_mask_path.exists():
        fsl_mask_path = data_dir / f"{subject_id}_fsl_bet_mask.nii.gz"

    print(f"Loading NeuroCompass mask: {nc_mask_path}")
    print(f"Loading FSL mask: {fsl_mask_path}")

    # Load masks
    try:
        nc_data, nc_affine, nc_header = load_mask(nc_mask_path)
        fsl_data, fsl_affine, fsl_header = load_mask(fsl_mask_path)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Available files in data directory:")
        for f in data_dir.rglob("*.nii.gz"):
            print(f"  {f}")
        return False

    # Get voxel spacing
    voxel_spacing = tuple(np.abs(np.diag(nc_affine)[:3]))
    print(f"Voxel spacing: {voxel_spacing} mm")

    # Compute surface distance map
    print("Computing surface distance map...")
    distance_map, nc_surface, fsl_surface = compute_surface_distance_map(
        nc_data, fsl_data, voxel_spacing)

    # Create disagreement visualization
    print("Creating disagreement visualization...")
    agreement_map = create_disagreement_visualization(nc_data, fsl_data, distance_map)

    # Select representative slices
    representative_slices = select_representative_slices(nc_data, n_slices=3)
    print(f"Selected representative slices: {representative_slices}")

    # Create figure
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    fig.suptitle(f'Boundary Discrepancies: {subject_id} (HD95 = 37.12 mm)',
                fontsize=16, fontweight='bold')

    # Custom colormap for disagreement visualization
    colors = ['black',      # Background
             'lightgray',   # Agreement
             'red',         # NeuroCompass only
             'blue',        # FSL only
             'yellow']      # High disagreement
    cmap = ListedColormap(colors)

    # Plot slices
    for i, slice_idx in enumerate(representative_slices):
        # Top row: Original masks overlay
        ax_top = axes[0, i]

        # Create RGB overlay
        rgb_image = np.zeros((nc_data.shape[0], nc_data.shape[1], 3))

        # NeuroCompass in red channel
        nc_slice = nc_data[:, :, slice_idx]
        rgb_image[:, :, 0] = (nc_slice > 0.5) * 0.7

        # FSL in blue channel
        fsl_slice = fsl_data[:, :, slice_idx]
        rgb_image[:, :, 2] = (fsl_slice > 0.5) * 0.7

        # Overlap in white (red + blue)
        overlap = np.logical_and(nc_slice > 0.5, fsl_slice > 0.5)
        rgb_image[overlap, :] = [1.0, 1.0, 1.0]  # White for overlap

        ax_top.imshow(np.rot90(rgb_image), origin='lower')
        ax_top.set_title(f'Slice {slice_idx}\nMask Overlay')
        ax_top.set_xlabel('NeuroCompass (Red), FSL (Blue), Overlap (White)')
        ax_top.axis('off')

        # Bottom row: Distance-based disagreement
        ax_bottom = axes[1, i]

        distance_slice = distance_map[:, :, slice_idx]
        agreement_slice = agreement_map[:, :, slice_idx]

        im = ax_bottom.imshow(np.rot90(agreement_slice),
                            origin='lower', cmap=cmap, vmin=0, vmax=4)
        ax_bottom.set_title(f'Disagreement Map\nMax Distance: {np.max(distance_slice):.1f} mm')
        ax_bottom.axis('off')

    # Add colorbar for disagreement map
    cbar = plt.colorbar(im, ax=axes[1, :], orientation='horizontal',
                       fraction=0.05, pad=0.1, shrink=0.8)
    cbar.set_ticks([0, 1, 2, 3, 4])
    cbar.set_ticklabels(['Background', 'Agreement', 'NC Only', 'FSL Only', 'High Disagreement'])

    # Add statistics text
    total_voxels = np.sum((nc_data > 0.5) | (fsl_data > 0.5))
    agreement_voxels = np.sum((nc_data > 0.5) & (fsl_data > 0.5))
    disagreement_voxels = total_voxels - agreement_voxels

    stats_text = f"""Subject: {subject_id}
HD95: 37.12 mm (Maximum across cohort)
ASSD: 10.03 mm
Dice: 0.819
Total Brain Voxels: {total_voxels:,}
Agreement: {agreement_voxels:,} ({100*agreement_voxels/total_voxels:.1f}%)
Disagreement: {disagreement_voxels:,} ({100*disagreement_voxels/total_voxels:.1f}%)"""

    fig.text(0.02, 0.02, stats_text, fontsize=10, verticalalignment='bottom',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

    plt.tight_layout()

    # Save figure
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "figure2_boundary_differences.png"

    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    print(f"Figure saved to: {output_path}")

    # Also save high-res version for paper
    output_path_hires = output_dir / "figure2_boundary_differences_hires.png"
    plt.savefig(output_path_hires, dpi=600, bbox_inches='tight', facecolor='white')
    print(f"High-res figure saved to: {output_path_hires}")

    plt.show()

    return True


def main():
    parser = argparse.ArgumentParser(description='Generate Figure 2: Boundary discrepancies visualization')
    parser.add_argument('--data-dir', type=str,
                       default='/home/kallian0304/NeuroCompass/push/neurocompass_preprint',
                       help='Directory containing mask files')
    parser.add_argument('--output-dir', type=str,
                       default='/home/kallian0304/NeuroCompass/push/neurocompass_preprint/paper',
                       help='Output directory for figure')
    parser.add_argument('--subject', type=str, default='sub-001',
                       help='Subject ID (should be the one with maximum HD95)')

    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    output_dir = Path(args.output_dir)

    print("=" * 60)
    print("Figure 2 Generation: Boundary Discrepancies Visualization")
    print("=" * 60)
    print(f"Data directory: {data_dir}")
    print(f"Output directory: {output_dir}")
    print(f"Subject: {args.subject}")
    print()

    success = create_figure2(data_dir, output_dir, args.subject)

    if success:
        print("\n" + "=" * 60)
        print("✅ Figure 2 generated successfully!")
        print("Files created:")
        print(f"  - {output_dir}/figure2_boundary_differences.png (300 DPI)")
        print(f"  - {output_dir}/figure2_boundary_differences_hires.png (600 DPI)")
        print("=" * 60)
    else:
        print("\n❌ Failed to generate Figure 2")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())