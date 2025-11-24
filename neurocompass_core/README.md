# NeuroCompass Core Implementation (Placeholder)

### 🔒 This directory does **not** contain the NeuroCompass implementation.

The full NeuroCompass brain-extraction engine is currently under active development and validation in a **private repository**.  
This `neurocompass_core/` directory is a placeholder indicating where the implementation will be located in a future public release.

At the preprint stage (v1/v2), the core code is intentionally withheld to:

- avoid premature use of an unvalidated algorithm in clinical or research pipelines,
- allow proper validation against expert-annotated datasets (LPBA40, IBSR18, etc.),
- and prevent fragmentation or unofficial forks before the method is scientifically finalized.

---

## 📌 What This Directory Contains Now

- `README.md` – this file  
- (optionally) an empty `__init__.py` or `.gitkeep` to keep the directory under version control  

No algorithmic code is included here.

---

## 📌 What Will Be Released in the Future

Once Version 3 (gold-standard validation) is complete and the associated paper is submitted/accepted, a public release will include:

- the complete NeuroCompass brain-extraction pipeline,  
- GPU and CPU backends,  
- preprocessing utilities,  
- boundary refinement components,  
- a command-line interface (CLI), and  
- tests and example workflows.

That release will likely appear as a **separate, dedicated implementation repository** (e.g. `neurocompass`), referenced from this preprint repo.

---

## 🧪 For Collaborators

If you are interested in:

- testing NeuroCompass on additional datasets,  
- contributing to validation on expert-annotated data, or  
- exploring integration into existing neuroimaging pipelines,

you may contact the authors for potential early-access collaboration.

📨 **Contact:** *jlchen7080@gmail.com*

---

For now, please refer to the root-level `README.md` for information on the **analysis and benchmarking scripts** that are publicly available.