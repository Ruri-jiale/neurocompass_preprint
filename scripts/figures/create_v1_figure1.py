#!/usr/bin/env python3
"""
Create Figure 1: Comprehensive Performance Summary for NeuroCompass paper.
Updated to include GPU/CPU performance comparison and cross-platform validation.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for publication-quality figures
plt.style.use('default')
sns.set_palette("Set2")

def create_performance_summary():
    """Create comprehensive performance visualization."""

    data_file = Path(__file__).resolve().parents[2] / "results" / "v1_results" / "figure1_data.json"
    if not data_file.exists():
        raise FileNotFoundError(f"Missing figure data JSON: {data_file}")
    with data_file.open("r", encoding="utf-8") as f:
        content = pd.read_json(f, typ="series")
    df = pd.DataFrame(content["subjects"])

    # Create figure with subplots
    fig, axes = plt.subplots(2, 3, figsize=(16, 11))

    # Panel A: Dice coefficient distribution
    axes[0,0].bar(df['subject'], df['dice'], color='#66c2a5', alpha=0.8)
    axes[0,0].axhline(y=np.mean(df['dice']), color='red', linestyle='--',
                      label=f'Mean: {np.mean(df["dice"]):.3f}±{np.std(df["dice"]):.3f}')
    axes[0,0].set_ylabel('Dice Coefficient')
    axes[0,0].set_title('A. Volumetric Agreement\n(Dice Coefficient)')
    axes[0,0].set_ylim(0.8, 0.9)
    axes[0,0].legend()
    axes[0,0].tick_params(axis='x', rotation=45)

    # Panel B: HD95 distribution
    axes[0,1].bar(df['subject'], df['hd95_mm'], color='#fc8d62', alpha=0.8)
    axes[0,1].axhline(y=np.mean(df['hd95_mm']), color='red', linestyle='--',
                      label=f'Mean: {np.mean(df["hd95_mm"]):.1f}±{np.std(df["hd95_mm"]):.1f} mm')
    axes[0,1].set_ylabel('HD95 Distance (mm)')
    axes[0,1].set_title('B. Boundary Discrepancy\n(95th Percentile Hausdorff Distance)')
    axes[0,1].legend()
    axes[0,1].tick_params(axis='x', rotation=45)

    # Panel C: Volume ratio
    axes[0,2].bar(df['subject'], df['volume_ratio'], color='#8da0cb', alpha=0.8)
    axes[0,2].axhline(y=1.0, color='black', linestyle='-', alpha=0.5, label='Perfect Agreement')
    axes[0,2].axhline(y=np.mean(df['volume_ratio']), color='red', linestyle='--',
                      label=f'Mean: {np.mean(df["volume_ratio"]):.3f}±{np.std(df["volume_ratio"]):.3f}')
    axes[0,2].set_ylabel('Volume Ratio (NC/FSL)')
    axes[0,2].set_title('C. Volume Consistency\n(NeuroCompass / FSL BET)')
    axes[0,2].set_ylim(1.0, 1.05)
    axes[0,2].legend()
    axes[0,2].tick_params(axis='x', rotation=45)

    # Panel D: Processing time comparison (grouped bar chart)
    x = np.arange(len(df['subject']))
    width = 0.25

    axes[1,0].bar(x - width, df['nc_gpu_time_s'], width, label='NeuroCompass GPU',
                  color='#e78ac3', alpha=0.8)
    axes[1,0].bar(x, df['nc_cpu_time_s'], width, label='NeuroCompass CPU',
                  color='#a6d854', alpha=0.8)
    axes[1,0].bar(x + width, df['fsl_cpu_time_s'], width, label='FSL BET CPU',
                  color='#ffd92f', alpha=0.8)

    # Add mean lines
    axes[1,0].axhline(y=np.mean(df['nc_gpu_time_s']), color='#e78ac3', linestyle='--', alpha=0.7)
    axes[1,0].axhline(y=np.mean(df['nc_cpu_time_s']), color='#a6d854', linestyle='--', alpha=0.7)
    axes[1,0].axhline(y=np.mean(df['fsl_cpu_time_s']), color='#ffd92f', linestyle='--', alpha=0.7)

    axes[1,0].set_xlabel('Subject')
    axes[1,0].set_ylabel('Processing Time (seconds)')
    axes[1,0].set_title('D. Cross-Platform Performance\n(GPU vs CPU Implementation)')
    axes[1,0].set_xticks(x)
    axes[1,0].set_xticklabels(df['subject'], rotation=45)
    axes[1,0].legend()
    axes[1,0].grid(axis='y', alpha=0.3)

    # Panel E: Correlation analysis
    axes[1,1].scatter(df['dice'], df['hd95_mm'], color='#66c2a5', s=100, alpha=0.8)
    for i, txt in enumerate(df['subject']):
        axes[1,1].annotate(txt.replace('sub-', ''), (df['dice'].iloc[i], df['hd95_mm'].iloc[i]),
                          xytext=(5, 5), textcoords='offset points', fontsize=10)

    # Calculate correlation
    corr = np.corrcoef(df['dice'], df['hd95_mm'])[0,1]
    axes[1,1].set_xlabel('Dice Coefficient')
    axes[1,1].set_ylabel('HD95 Distance (mm)')
    axes[1,1].set_title(f'E. Dice vs HD95 Correlation\n(r = {corr:.3f})')

    # Panel F: Summary statistics table
    axes[1,2].axis('off')

    # Create comprehensive summary statistics
    summary_stats = [
        ['Metric', 'Mean ± SD', 'Range'],
        ['Dice Coefficient', f'{np.mean(df["dice"]):.3f} ± {np.std(df["dice"]):.3f}',
         f'{np.min(df["dice"]):.3f} - {np.max(df["dice"]):.3f}'],
        ['HD95 (mm)', f'{np.mean(df["hd95_mm"]):.1f} ± {np.std(df["hd95_mm"]):.1f}',
         f'{np.min(df["hd95_mm"]):.1f} - {np.max(df["hd95_mm"]):.1f}'],
        ['ASSD (mm)', f'{np.mean(df["assd_mm"]):.1f} ± {np.std(df["assd_mm"]):.1f}',
         f'{np.min(df["assd_mm"]):.1f} - {np.max(df["assd_mm"]):.1f}'],
        ['Volume Ratio', f'{np.mean(df["volume_ratio"]):.3f} ± {np.std(df["volume_ratio"]):.3f}',
         f'{np.min(df["volume_ratio"]):.3f} - {np.max(df["volume_ratio"]):.3f}'],
        ['', '', ''],  # Separator
        ['Processing Time (s)', '', ''],
        ['  NC GPU', f'{np.mean(df["nc_gpu_time_s"]):.1f} ± {np.std(df["nc_gpu_time_s"]):.1f}',
         f'{np.min(df["nc_gpu_time_s"]):.1f} - {np.max(df["nc_gpu_time_s"]):.1f}'],
        ['  NC CPU', f'{np.mean(df["nc_cpu_time_s"]):.1f} ± {np.std(df["nc_cpu_time_s"]):.1f}',
         f'{np.min(df["nc_cpu_time_s"]):.1f} - {np.max(df["nc_cpu_time_s"]):.1f}'],
        ['  FSL CPU', f'{np.mean(df["fsl_cpu_time_s"]):.1f} ± {np.std(df["fsl_cpu_time_s"]):.1f}',
         f'{np.min(df["fsl_cpu_time_s"]):.1f} - {np.max(df["fsl_cpu_time_s"]):.1f}']
    ]

    table = axes[1,2].table(cellText=summary_stats[1:], colLabels=summary_stats[0],
                           cellLoc='left', loc='center', bbox=[0, 0, 1, 1])
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 1.5)

    # Style the table
    for i in range(len(summary_stats)):
        for j in range(len(summary_stats[0])):
            if i == 0:  # Header
                table[(i, j)].set_facecolor('#E6E6FA')
                table[(i, j)].set_text_props(weight='bold')
            elif i == 6 or summary_stats[i][0] == 'Processing Time (s)':  # Section headers
                table[(i-1, j)].set_facecolor('#F0F8FF')
                table[(i-1, j)].set_text_props(weight='bold')

    axes[1,2].set_title('F. Summary Statistics\n(n=5 subjects)')

    plt.tight_layout()

    # Save figure
    plt.savefig('figure1_performance_summary_updated.png', dpi=300, bbox_inches='tight')
    plt.savefig('figure1_performance_summary_updated.pdf', dpi=300, bbox_inches='tight')

    print("Updated Figure 1 saved as:")
    print("- figure1_performance_summary_updated.png")
    print("- figure1_performance_summary_updated.pdf")

    plt.show()

if __name__ == "__main__":
    create_performance_summary()
