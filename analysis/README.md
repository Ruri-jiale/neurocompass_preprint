## Analysis Folder Purpose
- Houses **reproducible, publication-facing analysis scripts** for the preprint. Everything here runs on already generated benchmark artifacts (CSV/NIfTI) and produces manuscript-ready tables/JSON/figures. No core algorithm code is exposed.
- Designed for clean-room reproduction: point at `results/v1_results` (generated via `scripts/run_v1_pipeline.py`) and regenerate statistics/plots used in the paper.

## Layout (v1 focus)
- `v1/`
  - `compute_summary_stats.py`: builds `summary_for_paper.json` (single source of truth for all cited numbers).
  - `build_figure1_data.py`: assembles per-subject metrics into `figure1_data.json` for Figure 1.
- `common/`
  - `utils.py`: CSV/JSON helpers, SHA-256 provenance, base statistics.
  - `metrics.py`: Dice/Jaccard/HD95/ASSD/volume helpers (numpy only).
  - `plotting.py`: consistent Matplotlib/Seaborn styling.
  - Shared modules keep analysis reproducible without exposing core code; both v1/v2 scripts import from here.
- `figures/`
  - `create_v1_figure1.py` (in `scripts/figures/`): reads `figure1_data.json` to render Figure 1 (no hard-coded values).
- Legacy top-level script `dice_comparison.py`: reads v1 CSV to create additional plots/reports.

## How to Run (v1)
```bash
# 1) Prepare v1 results + JSON (uses requirements.txt core section)
python scripts/run_v1_pipeline.py

# 2) Generate Figure 1 from JSON
python scripts/figures/create_v1_figure1.py

# 3) Optional: extra Dice plots/reports
python analysis/dice_comparison.py \
  --dice_csv results/v1_results/dice_evaluation_results.csv \
  --output_dir results/v1_results/dice_analysis
```

Artifacts land in `results/v1_results/` and the repo root (`figure1_performance_summary_updated.(png|pdf)`). These paths are whitelisted in `.gitignore` so JSON/plots can be versioned if needed.

Artifacts land in `results/v1_results/` and the repo root (`figure1_performance_summary_updated.(png|pdf)`).

## Relationship to neurocompass_core
- `analysis/` is **analysis-only**; it consumes benchmark outputs and produces evidence/visuals.
- `neurocompass_core/` is an embargoed placeholder for the future public implementation (v3). No algorithm code lives in `analysis/`, and `analysis/` does not depend on private core modules.
