## NeuroCompass — Versioning Overview

This document summarizes the versioning scheme for the **NeuroCompass (preprint repository)** and clarifies how each version corresponds to stages of scientific analysis, validation, and future implementation release.

---

# 📌 Versioning Philosophy

NeuroCompass uses a **three-stage scientific versioning model**:

* **v1 / v2** → *Analysis releases* (public)
* **v3** → *Implementation release* (future, private until validated)

Only **validated and documented components** will be publicly released.
Core algorithm code is not part of v1/v2 and remains private until v3 is completed.

---

# 🧪 Version 1 — Pilot Analysis Release

**Tag:** `v1`
**Status:** ✔ Completed
**Public:** ✔ Yes (analysis scripts & results only)
**Implementation:** ✘ Not included

### Summary

Version 1 corresponds to the **5-subject pilot study** conducted using:

* FSL BET as the reference implementation
* Early prototype outputs of NeuroCompass (not public)
* Dice/Jaccard/HD95/ASSD evaluated on OpenNeuro ds003346

This version demonstrates the feasibility of GPU-accelerated morphological pipelines, but does **not** include the NeuroCompass implementation itself.

### Included in this repository

* Analysis scripts (`analysis/`, `scripts/`)
* Evaluation notebooks
* Result files (`results/v1_*`)
* Figures for the pilot study

### Not included

* NeuroCompass algorithm
* GPU/CPU morphological engine
* Threshold estimation methods

---

# 🧪 Version 2 — 79-Subject Algorithmic Evaluation

**Tag:** `v2`
**Status:** ✔ Completed
**Public:** ✔ Yes (analysis scripts & results only)
**Implementation:** ✘ Not included

### Summary

Version 2 corresponds to the **79-subject algorithmic consistency study**, expanding on the pilot analysis to examine:

* Inter-subject variability
* Boundary metrics distribution
* Agreement stability with FSL BET
* Processing time characterization

This version provides a large-scale assessment of NeuroCompass prototype behavior but still uses pre-release internal code that is not part of this repository.

### Included

* Full evaluation pipeline
* Expanded metrics (HD95, ASSD, volume ratios)
* Visualizations of per-subject distributions
* Reproducible analysis workflow

### Not included

* Core implementation
* GPU operators / custom kernels
* Brain extraction pipeline code

---

# 🔬 Version 3 — Gold-Standard Validation & Implementation Release

**Tag:** `v3`
**Status:** 🚧 In preparation
**Public:** ❌ Not yet
**Implementation:** 🔒 Private (until validation finished)

### Summary

Version 3 is the **scientific release version**, marking the completion of:

* LPBA40 expert-annotated validation
* IBSR18 benchmark testing
* Parameter optimization
* Robustness across scanners, subjects, and acquisition protocols
* Finalization of the NeuroCompass algorithm and API

When v3 is ready, the **full implementation** will be released in a **separate public repository** (e.g., `neurocompass`) and referenced from this preprint repository.

### Planned contents

* NeuroCompass full brain extraction engine
* GPU & CPU backends
* Preprocessing utilities
* Boundary refinement modules
* CLI + Python API
* Comprehensive test suite
* Documentation & examples

### No timeline is guaranteed

The v3 release date depends entirely on the completion of scientific validation.
Releasing the algorithm prematurely could cause misuse and undermine scientific integrity.

---

# 🔒 Implementation Repository (Private)

The actual NeuroCompass implementation currently lives in a **private development repository** and is versioned independently of this preprint repository.

This preprint repository tracks **scientific analysis versions**, not algorithm versions.

---

# 📜 Citation Information

If you reference results from v1/v2, please cite:

> NeuroCompass: GPU-accelerated brain extraction (preprint).
> bioRxiv, in preparation.

A formal citation entry will be added once the preprint is posted.

---

# 🧭 Summary Table

| Version | Type                  | Public?   | Contains Implementation? | Description                                    |
| ------- | --------------------- | --------- | ------------------------ | ---------------------------------------------- |
| **v1**  | Pilot analysis        | ✔ Yes     | ✘ No                     | 5-subject exploratory analysis                 |
| **v2**  | Large-cohort analysis | ✔ Yes     | ✘ No                     | 79-subject consistency study                   |
| **v3**  | Validated release     | ❌ Not yet | 🔒 Will include          | Gold-standard validation + full implementation |

---

# 🧠 Final Notes

This repository is the **analysis companion** for the NeuroCompass project.
The implementation will only be released after rigorous validation to ensure accuracy, reproducibility, and responsible scientific practice.

For questions or early-access requests:
📨 **[jlchen7080@gmail.com](mailto:jlchen7080@gmail.com)**