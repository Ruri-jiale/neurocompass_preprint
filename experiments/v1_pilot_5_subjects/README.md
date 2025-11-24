# v1 Pilot Study — Reproduction Notes

This folder documents the exact inputs, environment assumptions, and commands required to regenerate the five-subject NeuroCompass vs FSL BET comparison used throughout the preprint.

## Dataset
- Source: **OpenNeuro ds003346 (SUDMEX_CONN)**, T1-weighted (`anat/*_T1w.nii.gz`) volumes.
- Subjects: `sub-001` … `sub-005`
- Expected local layout:
  ```
  data/openneuro/
    sub-001/anat/sub-001_T1w.nii.gz
    …
    sub-005/anat/sub-005_T1w.nii.gz
  ```
- Download options:
  - `openneuro-py download --dataset ds003346 --include sub-00{1..5}`
  - or manual download from https://openneuro.org/datasets/ds003346

## Required Inputs for Analysis
The preprint repository already ships the benchmark-derived CSV files under `results/v1_results/`:
- `dice_evaluation_results.csv`
- `unified_bet_benchmark_results.csv`
- `bet_symlink_test_neurocompass.csv`

If you need to regenerate these CSVs, run the internal benchmark scripts from the root repository (`benchmarks/early_5_subjects/...`). Otherwise, proceed directly to the steps below.

## Reproducing the Numbers in the Paper
1. Activate the NeuroCompass analysis environment (see `environment.yml` in the repo root).
2. Execute the v1 pipeline helper:
   ```bash
   python scripts/run_v1_pipeline.py
   ```
   This copies the canonical CSVs into `results/v1_results/` and regenerates `summary_for_paper.json`, which serves as the single source of truth for manuscript statistics.
3. (Optional) Generate custom plots or tables by running the notebooks/scripts inside `analysis/v1/`.

## Outputs
Running the pipeline produces:
- `results/v1_results/summary_for_paper.json`
- Copies of the raw benchmark CSVs (for archival and submission)
- Provenance hashes embedded in the JSON for auditability

Use `summary_for_paper.json` when updating manuscript values to ensure consistency across all documents.
