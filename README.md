# NeuroCompass — GPU-Accelerated Brain Extraction (Preprint Repository)

### Analysis-first public release for manuscript reproducibility

This repository captures the **scientific evidence** supporting NeuroCompass—a GPU-accelerated brain-extraction prototype that remains private until expert-annotated validation is complete. Everything here is geared toward reproducing the bioRxiv submission (metrics, figures, benchmarking scripts, and study documentation).

---

## Scope
- ✅ Self-contained re-analysis for the **v1 (5-subject pilot)** and **v2 (79-subject cohort)** studies.
- ✅ Benchmarking workflows that compare NeuroCompass outputs with FSL BET reference masks.
- ✅ Ready-to-submit manuscript assets (`paper/`) plus aggregated results and plots.
- 🔒 The actual NeuroCompass engine stays outside this repo; `neurocompass_core/` only documents the future release.

---

## Directory Map
| Path | Purpose | Notes |
|------|---------|-------|
| `analysis/` | Dice/HD95/ASSD calculators, cohort statistics, plotting helpers. | Split into `v1/` and future `v2/` pipelines with shared utilities. |
| `experiments/` | Subject manifests, configs, notebooks/noted procedures. | Mirrors the setup used for each study. |
| `neurocompass_core/` | Placeholder + API notes for the private implementation. | Filled once the validated release (v3) ships. |
| `paper/` | Manuscript draft, figures, submission checklist. | Synchronized with `/paper` in the main repo. |
| `results/` | Final CSV/JSON tables and rendered figures for each version. | No raw medical data included. |
| `scripts/` | Entry points (`run_v1_pipeline.py`, etc.) and packaging helpers. | Designed for clean-room reproduction. |
| `VERSION.md` | Explains the v1/v2/v3 lifecycle. | Updated alongside milestones. |

---

## Reproducing v1 (5 sujets)
```bash
python scripts/run_v1_pipeline.py
```
This copies the canonical benchmark CSVs into `results/v1_results/` and rebuilds `summary_for_paper.json`, which is the single source of truth for all manuscript statistics. See `experiments/v1_pilot_5_subjects/README.md` for the required OpenNeuro inputs.

---

## Release Roadmap
1. **Version 1 (v1)** — 5-subject pilot (**completed**)  
   - Focus: overlap metrics + initial timing comparison vs FSL BET.  
   - Deliverables: Dice/Jaccard/volume/HD95 stats, Figure 1 prototype.

2. **Version 2 (v2)** — 79-subject algorithmic evaluation (**completed**)  
   - Focus: distribution-level analysis of Dice/HD95/ASSD, stability assessments, QC checks.  
   - Deliverables: cohort tables, violin plots, expanded benchmarking narrative.

3. **Version 3 (v3)** — Gold-standard validation + public implementation (**in preparation**)  
   - Focus: LPBA40 + IBSR18 + pathological cohorts, parameter tuning, reproducible pipelines.  
   - Deliverables: code release (separate repo), API docs, unit/integration tests.

This repository only carries v1/v2 analytical assets; v3 will reference a new implementation repository once validation locks.

---

## Collaboration & Early Access
Researchers who want to:
- perform independent validation,
- contribute multi-center / pathological datasets, or
- stress-test the analysis pipeline

can request access to the private implementation roadmap via **jlchen7080@gmail.com**.  
Expect NDAs, IRB clearances, or data-use agreements for any shared patient data.

---

## Citation
If you reuse the analyses, figures, or tables hosted here:

> NeuroCompass: GPU-accelerated brain extraction (preprint, Year).  
> bioRxiv, in preparation.

(We will update this section with the DOI once the preprint is posted.)

---

## How to Support
- ⭐ Star the public repository to surface the project.
- 🐞 File reproducibility or documentation issues.
- 💬 Suggest validation scenarios or additional QC metrics.

NeuroCompass aims to make GPU-accelerated neuroimaging **accessible, reproducible, and scientifically credible**. This preprint repository documents the evaluation path while the core algorithm continues to mature privately.
