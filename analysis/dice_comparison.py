#!/usr/bin/env python3
"""
Dice Coefficient Analysis for NeuroCompass vs FSL BET
Version 1.0 - Pilot Study Analysis

This script calculates and visualizes Dice similarity coefficients
between NeuroCompass and FSL BET brain extraction results.

Usage:
    # v1 example: use pre-copied results under results/v1_results
    python dice_comparison.py --input_dir results/v1_results --output_dir plots/

Requirements:
    - pandas
    - matplotlib
    - seaborn
"""

import argparse
import sys
import json
from pathlib import Path
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import List


def load_aggregate_metrics(csv_path: Path) -> pd.DataFrame:
    """Load per-subject Dice metrics from the v1 results CSV."""
    if not csv_path.exists():
        raise FileNotFoundError(f"Dice CSV not found: {csv_path}")
    return pd.read_csv(csv_path)


def create_visualizations(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Create publication-quality visualizations.

    Args:
        df: DataFrame with analysis results
        output_dir: Directory to save plots
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    # Set style for publication-quality plots
    plt.style.use('seaborn-v0_8-whitegrid')
    sns.set_palette("husl")

    # Figure 1: Dice coefficient distribution
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Histogram
    ax1.hist(df['dice_coefficient'], bins=10, alpha=0.7, edgecolor='black')
    ax1.axvline(df['dice_coefficient'].mean(), color='red', linestyle='--',
                label=f'Mean: {df["dice_coefficient"].mean():.3f}')
    ax1.set_xlabel('Dice Coefficient')
    ax1.set_ylabel('Frequency')
    ax1.set_title('Distribution of Dice Coefficients\n(NeuroCompass vs FSL BET)')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Box plot
    box_plot = ax2.boxplot(df['dice_coefficient'], patch_artist=True)
    box_plot['boxes'][0].set_facecolor('lightblue')
    ax2.set_ylabel('Dice Coefficient')
    ax2.set_title('Dice Coefficient Summary')
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / 'dice_distribution.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'dice_distribution.pdf', bbox_inches='tight')
    plt.close()

    # Figure 2: Volume comparison
    fig, ax = plt.subplots(1, 1, figsize=(8, 6))

    # volume columns in the v1 CSV
    ax.scatter(df['fsl_voxel_count'], df['neurocompass_voxel_count_resampled'],
               alpha=0.7, s=100, edgecolors='black', linewidth=0.5)

    # Add identity line
    min_vol = min(df['fsl_voxel_count'].min(), df['neurocompass_voxel_count_resampled'].min())
    max_vol = max(df['fsl_voxel_count'].max(), df['neurocompass_voxel_count_resampled'].max())
    ax.plot([min_vol, max_vol], [min_vol, max_vol], 'r--', alpha=0.8, label='Perfect Agreement')

    ax.set_xlabel('FSL BET Volume (voxels)')
    ax.set_ylabel('NeuroCompass Volume (voxels)')
    ax.set_title('Brain Volume Comparison')
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / 'volume_comparison.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'volume_comparison.pdf', bbox_inches='tight')
    plt.close()

    # Figure 3: Individual subject results
    fig, ax = plt.subplots(1, 1, figsize=(10, 6))

    x_pos = range(len(df))
    bars = ax.bar(x_pos, df['dice_coefficient'], alpha=0.7, edgecolor='black', linewidth=0.5)

    # Color bars based on performance
    for i, bar in enumerate(bars):
        dice_val = df.iloc[i]['dice_coefficient']
        if dice_val >= 0.8:
            bar.set_color('green')
        elif dice_val >= 0.6:
            bar.set_color('orange')
        else:
            bar.set_color('red')

    ax.axhline(df['dice_coefficient'].mean(), color='blue', linestyle='--',
               label=f'Mean: {df["dice_coefficient"].mean():.3f}')

    ax.set_xlabel('Subject')
    ax.set_ylabel('Dice Coefficient')
    ax.set_title('Individual Subject Performance')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(df['subject'], rotation=45)
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / 'individual_results.png', dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / 'individual_results.pdf', bbox_inches='tight')
    plt.close()

    print(f"Plots saved to: {output_dir}")


def generate_summary_report(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Generate summary statistics report.

    Args:
        df: DataFrame with results
        output_dir: Directory to save report
    """
    # Calculate summary statistics
    stats = {
        'n_subjects': len(df),
        'dice_mean': df['dice_coefficient'].mean(),
        'dice_std': df['dice_coefficient'].std(),
        'dice_median': df['dice_coefficient'].median(),
        'dice_min': df['dice_coefficient'].min(),
        'dice_max': df['dice_coefficient'].max(),
        'volume_ratio_mean': df['volume_ratio'].mean(),
        'volume_ratio_std': df['volume_ratio'].std(),
        'analysis_timestamp': datetime.now().isoformat()
    }

    # Save as JSON
    with open(output_dir / 'summary_statistics.json', 'w') as f:
        json.dump(stats, f, indent=2)

    # Save as CSV
    df.to_csv(output_dir / 'detailed_results.csv', index=False)

    # Create text report
    report_text = f"""
NeuroCompass vs FSL BET - Dice Coefficient Analysis
================================================

Analysis Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Number of Subjects: {stats['n_subjects']}

Dice Coefficient Statistics:
---------------------------
Mean: {stats['dice_mean']:.4f} ± {stats['dice_std']:.4f}
Median: {stats['dice_median']:.4f}
Range: {stats['dice_min']:.4f} - {stats['dice_max']:.4f}

Volume Ratio Statistics:
------------------------
Mean: {stats['volume_ratio_mean']:.4f} ± {stats['volume_ratio_std']:.4f}

Quality Assessment:
------------------
Excellent (Dice ≥ 0.8): {len(df[df['dice_coefficient'] >= 0.8])}/{len(df)} subjects
Good (0.6 ≤ Dice < 0.8): {len(df[(df['dice_coefficient'] >= 0.6) & (df['dice_coefficient'] < 0.8)])}/{len(df)} subjects
Fair (Dice < 0.6): {len(df[df['dice_coefficient'] < 0.6])}/{len(df)} subjects

Note: This analysis is part of the NeuroCompass Version 1.0 pilot study.
For complete methodology and implementation details, see the associated publication.
"""

    with open(output_dir / 'analysis_report.txt', 'w') as f:
        f.write(report_text)

    print(f"Summary report saved to: {output_dir}")


def main():
    """Main analysis pipeline."""
    parser = argparse.ArgumentParser(
        description="Dice coefficient analysis for NeuroCompass vs FSL BET",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )

    parser.add_argument(
        '--dice_csv',
        type=Path,
        default=Path('results/v1_results/dice_evaluation_results.csv'),
        help='Path to dice_evaluation_results.csv generated by the v1 pipeline.'
    )

    parser.add_argument(
        '--output_dir',
        type=Path,
        default=Path('results/v1_results/dice_analysis'),
        help='Directory for analysis plots and summary.'
    )

    parser.add_argument(
        '--verbose',
        action='store_true',
        help='Enable verbose output'
    )

    args = parser.parse_args()

    print("NeuroCompass vs FSL BET - Dice Coefficient Analysis (v1 data)")
    print("=" * 60)

    df = load_aggregate_metrics(args.dice_csv)
    if args.verbose:
        print(f"Loaded {len(df)} rows from {args.dice_csv}")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    create_visualizations(df, args.output_dir)
    generate_summary_report(df, args.output_dir)

    print("\nAnalysis completed successfully!")
    print(f"Results saved to: {args.output_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
