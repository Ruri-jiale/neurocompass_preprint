# NeuroCompass — GPU-Accelerated Brain Extraction (Preprint Reproducibility Repository)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17725322.svg)](https://doi.org/10.5281/zenodo.17725322) [![License: MIT](https://img.shields.io/badge/License-MIT-ffc107.svg)](LICENSE) [![Release Stage: v1 analysis](https://img.shields.io/badge/release-v1%20analysis-0a84ff.svg)](VERSION.md)

### Analysis-first public release for manuscript reproducibility

This repository (and its Zenodo DOI snapshot) captures the **scientific evidence** supporting NeuroCompass—a GPU-accelerated brain-extraction prototype whose core implementation will be released once expert-annotated validation is complete. The public materials focus on reproducing the v1 (5-subject pilot) analysis that underpins our preprint package (Zenodo DOI, arXiv mirror in preparation) with transparent provenance: metrics, figures, benchmarking scripts, and study documentation. The v2 (79-subject cohort) analysis remains internal until the manuscript packet is finalized.

> **Status:** The Zenodo DOI serves as the canonical public record for the current release while the arXiv submission is being prepared as the long-term preprint home.

---

## Scope
- ✅ v1 (5-subject pilot) analysis — fully included in this repository.
- ⏳ v2 (79-subject cohort) analysis — completed internally; public release is planned once the extended manuscript is finalized.
- ✅ Benchmarking workflows that compare NeuroCompass outputs with FSL BET reference masks.
- ✅ Ready-to-submit manuscript assets (`paper/`) plus aggregated results and plots.
- 🔒 The actual NeuroCompass engine stays outside this repo; `neurocompass_core/` only documents the future release.

---

## Directory Map
| Path | Purpose | Notes |
|------|---------|-------|
| `analysis/` | Dice/HD95/ASSD calculators, cohort statistics, plotting helpers. | Public code covers `v1/`; `v2/` utilities remain private until release. |
| `experiments/` | Subject manifests, configs, notebooks/noted procedures. | Mirrors the setup used for each study. |
| `neurocompass_core/` | Placeholder + API notes for the private implementation. | Will be filled once the validated release (v3) ships. |
| `paper/` | Manuscript draft, figures, submission checklist. | Synchronized with `/paper` in the main repo. |
| `results/` | Final CSV/JSON tables and rendered figures for public versions (currently v1). | No raw medical data included. |
| `scripts/` | Entry points (`run_v1_pipeline.py`, etc.) and packaging helpers. | Designed for clean-room reproduction. |
| `VERSION.md` | Explains the v1/v2/v3 lifecycle. | Updated alongside milestones. |

---

## Reproducing v1 (5 subjects)
```bash
python scripts/run_v1_pipeline.py
```
This copies the canonical benchmark CSVs into `results/v1_results/` and rebuilds `summary_for_paper.json`, which is the single source of truth for all manuscript statistics. See `experiments/v1_pilot_5_subjects/README.md` for the required OpenNeuro inputs.

---

## Release Roadmap
1. **Version 1 (v1)** — 5-subject pilot (**completed**)  
   - Focus: overlap metrics + initial timing comparison vs FSL BET.  
   - Deliverables: Dice/Jaccard/volume/HD95 stats, Figure 1 prototype.

2. **Version 2 (v2)** — 79-subject algorithmic evaluation (**completed internally**)  
   - Focus: distribution-level analysis of Dice/HD95/ASSD, stability assessments, QC checks.  
   - Deliverables: cohort tables, violin plots, expanded benchmarking narrative (to be published alongside the manuscript).

3. **Version 3 (v3)** — Gold-standard validation + public implementation (**in preparation**)  
   - Focus: LPBA40 + IBSR18 + pathological cohorts, parameter tuning, reproducible pipelines.  
   - Deliverables: code release (separate repo), API docs, unit/integration tests.

This repository currently carries the v1 public analytical assets; the v2 package will be uploaded after manuscript submission, and v3 will reference a new implementation repository once validation locks.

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
If you reuse the analyses, figures, or tables hosted here, please cite the Zenodo deposit:

> NeuroCompass: GPU-accelerated brain extraction (preprint reproducibility repository).  
> Zenodo. https://doi.org/10.5281/zenodo.17725322

The DOI and badge above always resolve to the exact public snapshot archived on Zenodo (currently the v1 analysis; the v2 package will be attached after manuscript submission).

---

## How to Support
- ⭐ Star the public repository to surface the project.
- 🐞 File reproducibility or documentation issues.
- 💬 Suggest validation scenarios or additional QC metrics.

NeuroCompass aims to make GPU-accelerated neuroimaging **accessible, reproducible, and scientifically credible**. This preprint repository documents the evaluation path while the core algorithm continues to mature privately.

---

**Licensing note:** Code in this repository is released under the MIT License. The preprint PDF and other non-code artifacts distributed through the Zenodo record follow the Creative Commons Attribution 4.0 International (CC BY 4.0) license.
