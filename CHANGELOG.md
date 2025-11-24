# NeuroCompass — Changelog

This document tracks notable changes to the **NeuroCompass preprint repository**.
It reflects updates to *analysis code, evaluation workflows, results, and documentation*.

⚠️ **The core NeuroCompass implementation is private and is versioned separately.**
This changelog covers only the public analysis repository.

---

## [Unreleased] — Development

Changes currently in progress and not formally released.

### Added

* Initial versioning and release documentation (`README.md`, `VERSION.md`)
* Placeholder structure in `neurocompass_core/`
* CHANGELOG initialization

### Planned

* Additional evaluation metrics (robustness & sensitivity analyses)
* Cross-dataset reproducibility scripts
* Visualization enhancements

---

## [v2] — 79-Subject Algorithmic Evaluation

### Status: Released

### Type: Analysis-only (no implementation)

### Added

* Complete 79-subject evaluation pipeline
* Extended boundary metrics (HD95, ASSD, surface error maps)
* Per-subject and cohort-level Dice/Jaccard analysis
* Batch processing wrapper for bulk evaluation
* Updated figures and statistical summaries
* Reorganized directory structure for clarity (`analysis/`, `results/`)
* Enhanced FSL BET comparison workflows
* Dataset-wide performance characterization

### Improved

* More stable analysis scripts with clearer parameter definitions
* Standardized output structure for reproducibility
* Unified file naming conventions

### Fixed

* Minor inconsistencies in pilot analysis plotting
* Boundary distance metric edge cases for small components

---

## [v1] — 5-Subject Pilot Study

### Status: Released

### Type: Analysis-only (no implementation)

### Added

* Initial evaluation pipeline for pilot cohort
* Core metrics: Dice, Jaccard, HD95, ASSD
* FSL BET comparison wrapper and processing scripts
* Initial figures and summary tables
* Basic reproducibility scripts in `scripts/`
* Pilot results stored under `results/v1_*`

### Notes

* v1 relied on early prototype outputs of NeuroCompass (not public)
* v1 analyses established the design for v2 validation

---

## [v0] — Pre-public Release Initialization

### Status: Internal

### Type: Project setup

### Added

* Repository scaffolding
* Directory structure (`analysis/`, `experiments/`, `results/`, `neurocompass_core/`)
* Initial documentation files
* Internal development notes

---

## Versioning Model Summary

| Version | Contains Implementation? | Public?    | Description                                    |
| ------- | ------------------------ | ---------- | ---------------------------------------------- |
| **v0**  | ✘ No                     | ✘ Internal | Project initialization                         |
| **v1**  | ✘ No                     | ✔ Yes      | 5-subject pilot analysis                       |
| **v2**  | ✘ No                     | ✔ Yes      | 79-subject evaluation                          |
| **v3**  | ✔ Yes (future)           | ❌ Not yet  | Gold-standard validation + full implementation |

---

## Future Release (v3)

Version 3 will be the **first implementation release** once:

* LPBA40 and IBSR18 validation is complete
* Parameters are finalized
* Manuscript is submitted / accepted
* Reproducibility and documentation are complete

**v3 will form a separate public implementation repository** (e.g., `neurocompass`), referenced from this analysis repository.

---

## Changelog Conventions

* This changelog follows a scientific variant of the “Keep a Changelog” format.
* Dates are intentionally omitted to avoid premature commitments.
* Each entry documents meaningful scientific or analytical changes.