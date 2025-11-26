# NeuroCompass: A PyTorch Implementation of Morphological Brain Extraction with Pilot GPU Benchmarking Against FSL BET

**Author**: Jiale Chen, Independent Researcher (ORCID: [0009-0008-3902-9675](https://orcid.org/0009-0008-3902-9675))

## Abstract

**Background**: Brain extraction remains a fragile prerequisite for downstream neuroimaging analysis. Deep-learning skull-stripping tools such as HD-BET and SynthStrip attain near–inter-rater accuracy but depend on opaque models, curated training sets, and dedicated GPU infrastructure, whereas classical methods like FSL’s Brain Extraction Tool (BET) offer transparency yet still run on single-threaded CPU code.  
**Methods**: NeuroCompass is a PyTorch-based implementation of morphological skull stripping with a numerically equivalent SciPy CPU fallback. True spherical structuring elements are expressed via 3D convolutions, and preprocessing follows a Gaussian smoothing (σ = 1.0 mm), N4 bias correction, and 0.1–99.9th percentile normalization pipeline. We benchmarked NeuroCompass against FSL BET on five T1 volumes from the SUDMEX CONN dataset (OpenNeuro ds003346; three healthy controls, two cocaine use disorder cases), examining Dice, Jaccard, volume ratio, HD95, and ASSD using publicly released analysis scripts.  
**Results**: NeuroCompass achieved mean Dice 0.859 ± 0.028, Jaccard 0.754 ± 0.043, and a volume ratio of 1.035 ± 0.012 relative to BET, indicating that global overlap can broadly track the CPU reference on these pilot data. GPU inference required 6.15 ± 0.24 s per volume versus 5.76 ± 2.46 s for BET; CPU-only NeuroCompass runs (SciPy spherical morphology) averaged 11.52 ± 1.22 s. The absence of deformable-surface constraints resulted in large boundary deviations (HD95 29.14 ± 5.69 mm, ASSD 7.61 ± 1.42 mm), especially near inferior frontal and temporal bones.  
**Conclusions**: Single-volume GPU latency remains comparable to BET because PyTorch kernel launches and host-to-device transfers dominate the workload, yet the implementation provides a Python-native baseline that can be plugged into deep-learning training loops or batched GPU workflows. The sizeable HD95/ASSD errors and the limited pilot sample underline that this initial release is a feasibility study rather than a validated alternative. NeuroCompass should therefore be treated as an implementation-oriented baseline with public benchmarking artifacts that pave the way for forthcoming large-scale validation, batched throughput experiments, and geometric refinements.

**Keywords**: brain extraction, GPU acceleration, morphological operations, neuroimaging, pilot study

---

## Introduction

Separating brain tissue from surrounding skull and scalp structures—commonly termed brain extraction—sits at the foundation of most neuroimaging analyses.[1] Errors at this stage propagate through downstream processing, affecting registration accuracy and statistical outcomes. Manual tracing remains the gold standard when ultimate precision is required,[2] but automated methods are indispensable for modern datasets. Recent deep learning tools such as HD-BET and SynthStrip reach near–inter-rater agreement across diverse scanners,[3,4] yet they rely on curated training data, GPUs, and opaque models that may hinder debugging or teaching. In parallel, end-to-end preprocessing frameworks such as fMRIPrep make it routine to run complete structural and functional MRI pipelines with minimal manual intervention, but skull stripping in these systems is typically delegated to complex components that are not designed as lightweight teaching or baseline tools.[19]

Classical morphological or template-driven tools retain value because their behavior is interpretable, and transparent GPU baselines can contextualize data-rich approaches. BET remains one of the most validated skull-stripping methods,[5] alongside watershed-based FreeSurfer pipelines,[6] AFNI’s 3dSkullStrip,[7] and ANTs-based strategies.[8] Nevertheless, single-threaded CPU implementations are slow for large cohorts. While custom CUDA can accelerate processing,[9] high-level frameworks such as PyTorch,[10] MONAI,[11] and cuCIM[12] expose optimized GPU operations without sacrificing readability. A compact, transparent GPU implementation therefore complements modern deep-learning skull strippers and holistic preprocessing suites by providing interpretable building blocks within the PyTorch ecosystem.

### Scope of Version 1 and Roadmap

This arXiv submission constitutes **Version 1** of the NeuroCompass documentation. Its purpose is to publish the PyTorch morphological implementation, pilot-scale benchmarks, and the complete reproducibility channel (scripts, JSON summaries, figures) so that others can audit or extend the method. The code and results released here should therefore be regarded as an **implementation note / technical baseline**, not a clinically validated tool.

Version 2, already under active development, will:
- expand benchmarking to the full SUDMEX CONN cohort plus public datasets with expert masks (LPBA40, IBSR18, BraTS),
- release the optimized `neurocompass_core` repository, including GPU and CPU back ends, and
- compare against additional skull-stripping methods with expert-annotated validation.

By staging the release, we ensure that methodological transparency and reproducibility arrive immediately, while large-scale validation and a polished codebase follow once predefined quality thresholds are satisfied.

---

## Methods

### Implementation Framework

NeuroCompass is implemented in Python 3.9 using PyTorch 2.0 tensors. Classical morphological operations are expressed as 3D convolutions with spherical structuring elements following Soille’s formulation.[13] Preprocessing applies Gaussian smoothing with σ = 1.0 mm, N4 bias correction via ANTs N4ITK,[14] and histogram normalization using the 0.1–99.9th percentiles. Initial segmentation begins with a global threshold at μ − 0.5σ (whole-volume mean and standard deviation) and iteratively updates the threshold based on the current mask until the change in mean intensity falls below 1% or 10 iterations elapse. Morphological refinement performs erosion with radius 2.0 mm followed by dilation with radius 3.0 mm using spherical kernels. Finally, the largest connected component is retained as the brain mask. In addition to the PyTorch kernels, we maintain an isomorphic SciPy fallback that reproduces the spherical structuring elements on the CPU. The morphology consistency check bundled with the repository reports zero voxel differences between dilation/erosion outputs, ensuring numerical parity when GPUs are unavailable. Because every stage is implemented with PyTorch tensors, the pipeline can be embedded into autograd contexts and deep-learning data-loaders, even though the hard thresholding and connected-component steps remain non-differentiable preprocessing blocks rather than trainable layers.

### Validation Dataset

Five T1-weighted volumes (sub-001–sub-005) were drawn from the publicly available SUDMEX CONN dataset (OpenNeuro ds003346).[15,16] According to `participants.tsv`, the selected subset contains three healthy controls (group label “1”) and two cocaine use disorder cases (group label “2”), all scanned on a 3 T Siemens system with 1 mm³ isotropic voxels (ages 23–41 years, mean 28.2 ± 7.4). These volumes were converted to BIDS-NIfTI format under a CC0 license and serve as the only openly shareable data used in this project. The sample size was intentionally limited in this initial release so that we could publish intermediate benchmarking artifacts while the core implementation is prepared for open-source distribution. As all subjects originate from a single center and share adult age ranges, these data are suitable only for verifying that the PyTorch implementation can ingest BIDS-formatted images and match BET on the exact same inputs; they cannot support claims about clinical performance, robustness to scanner variation, or demographic fairness.

### Preprocessing and Timing Protocol

For benchmarking we precomputed Gaussian smoothing, N4 bias correction, and intensity normalization once per subject and stored the normalized volumes alongside BET inputs. Repository logs for the five-subject benchmark document that runtime measurements begin when the normalized T1 volume is loaded into memory and end after mask writing, ensuring that both NeuroCompass and BET were timed on identical inputs so that preprocessing differences cannot explain the observed latency or accuracy gaps.

### Comparative Analysis

FSL BET 6.0.5 served as the comparison baseline with default parameters. Both BET and NeuroCompass received identically preprocessed volumes to avoid confounding algorithmic differences with preprocessing effects. Agreement was quantified via Dice, Jaccard, volume ratio, HD95, and ASSD metrics.[17,18] Distance metrics were computed in physical units using voxel spacing from the NIfTI headers; binary masks were converted to surfaces via marching cubes, and symmetric surface-to-surface distances yielded HD95 and ASSD.

### Computational Environment

Experiments ran on Ubuntu 22.04 within WSL2 using an NVIDIA RTX 4060 Laptop GPU (8 GB VRAM) and an 8-core Intel CPU. Processing times included data loading, GPU memory allocation, computation, and writing of outputs but excluded library imports and driver initialization. Each measurement averaged five runs (coefficient of variation <5%) per volume without batching or multi-volume parallelism.

---

## Results

### Segmentation Accuracy

Figure 1 and Table 1 summarize per-subject metrics. NeuroCompass achieved Dice 0.859 ± 0.028 and volume ratio 1.035 ± 0.012. While Dice above 0.8 often indicates reasonable agreement,[17,18] we remain cautious because the sample size is small and comparisons reference another automated algorithm rather than expert annotations.

**Table 1. Segmentation comparison metrics (mean ± SD).**

| Subject | Dice | Jaccard | Volume Ratio | HD95 (mm) | ASSD (mm) |
|---------|------|---------|--------------|-----------|-----------|
| sub-001 | 0.819 | 0.694 | 1.047 | 37.12 | 10.03 |
| sub-002 | 0.842 | 0.727 | 1.036 | 25.35 | 6.93 |
| sub-003 | 0.868 | 0.767 | 1.036 | 22.70 | 6.43 |
| sub-004 | 0.880 | 0.785 | 1.014 | 28.34 | 7.04 |
| sub-005 | 0.887 | 0.798 | 1.040 | 32.21 | 7.63 |
| **Mean ± SD** | **0.859 ± 0.028** | **0.754 ± 0.043** | **1.035 ± 0.012** | **29.14 ± 5.69** | **7.61 ± 1.42** |

![Figure 1. Performance summary for five SUDMEX CONN subjects, showing Dice/Jaccard, HD95/ASSD, and GPU/CPU runtime comparisons.](figure1_performance_summary.png)

### Processing Performance

Table 2 reports runtime statistics. NeuroCompass GPU required 6.15 s on average versus 5.76 s for BET. CPU-only NeuroCompass took 11.52 s yet produced identical masks to the GPU variant. The limited sample makes statistical comparisons tentative, but the data suggest high-level GPU implementations can be competitive despite framework overheads.

**Table 2. Processing time comparison (seconds).**

| Method | Mean | Median | SD | Min | Max |
|--------|------|--------|----|-----|-----|
| NeuroCompass GPU | 6.15 | 6.13 | 0.24 | 5.91 | 6.48 |
| NeuroCompass CPU | 11.52 | 10.89 | 1.22 | 10.38 | 13.34 |
| FSL BET CPU | 5.76 | 4.25 | 2.46 | 3.94 | 9.52 |

Boundary metrics revealed substantial discrepancies (HD95 29.14 mm, ASSD 7.61 mm), especially in inferior frontal and temporal regions (Figure 2). These values are far larger than those reported by modern deep learning models such as HD-BET and SynthStrip, which typically achieve single-digit-millimeter HD95 on diverse datasets.[3,4]

![Figure 2. Boundary discrepancies for the case with maximum HD95 (37.12 mm), highlighting inferior frontal and temporal disagreements between NeuroCompass and FSL BET.](figure2_boundary_differences.png)

---

## Discussion

### Summary of Findings

Our experiments demonstrate that a compact PyTorch implementation of classical morphological brain extraction can approximately reproduce FSL BET in terms of global overlap (mean Dice 0.859) and volume ratio (1.035) on the five SUDMEX CONN subjects evaluated, while offering predictable GPU execution (6.15 s mean) and a transparent processing pipeline. These results position NeuroCompass as a practical, interpretable baseline for GPU-accelerated skull stripping workflows that require code readability or serve educational contexts.

### Relation to Deep Learning-Based Skull Stripping

Modern skull-stripping practice increasingly relies on deep learning methods such as HD-BET and SynthStrip, which reach near inter-rater agreement across scanners and patient populations.[3,4] Those systems, however, encapsulate their logic inside large convolutional networks that are expensive to retrain and difficult to debug when they misbehave on niche datasets. NeuroCompass occupies the complementary niche of a transparent, training-free module written entirely in PyTorch tensors. Because each stage is expressed with tensor operations, the pipeline can be dropped directly into a PyTorch `Dataset` or augmentation graph—even though the discrete thresholding and component-selection steps remain fixed, non-differentiable preprocessing blocks—allowing researchers to study how classical heuristics interact with learned components or to pretrain hybrid models that mix deterministic masks with learned refinements. The intent is therefore not to compete with state-of-the-art accuracy, but to supply a reproducible, code-readable baseline that fits naturally inside deep-learning toolchains.

### GPU Overhead, Batching Potential, and Bottlenecks

The benchmark CSVs show that NeuroCompass GPU inference trails BET by only 0.39 s per subject. This modest gap stems from two overhead terms that dominate when processing a single 256³ volume: (i) copying the normalized NIfTI array from host RAM to the GPU and allocating intermediate tensors, and (ii) launching multiple PyTorch convolution kernels whose startup costs exceed their arithmetic work. BET, in contrast, runs entirely in optimized C on the CPU and pays neither transfer nor kernel-launch penalties. The same overhead explains why the CPU-only fallback (SciPy) is slower still—Python dispatch costs and repeated allocation overshadow the underlying morphology. These observations suggest that the GPU advantages of NeuroCompass will only materialize once batches of volumes are processed concurrently or fused with downstream neural networks so that data stays resident on the device. Evaluating such batched pipelines, along with asynchronous I/O and pinned-memory staging, is therefore a key objective for the next phase of this project.

### CPU Fallback Behavior

The two-fold performance gap between the SciPy fallback and FSL BET illustrates different optimization priorities. BET implements a carefully tuned deformable surface in C/C++, whereas the NeuroCompass CPU path intentionally mirrors the PyTorch kernels via SciPy binary operations to guarantee numerical identity. This design sacrifices raw throughput in exchange for a single code path whose behavior is identical on CPU and GPU. For deployments that lack capable GPUs, BET currently remains a stronger choice for production use, while the SciPy path is best suited for validation, debugging, and methodological studies where numerical parity with the GPU implementation is important.

### Algorithmic Agreement Assessment

The achieved Dice coefficients (0.819–0.887) demonstrate substantial agreement between NeuroCompass and FSL BET according to established segmentation quality criteria.[17,18] However, this represents algorithm-to-algorithm comparison rather than validation against anatomical ground truth. The distance metrics (HD95: 29.14 mm, ASSD: 7.61 mm) indicate meaningful boundary differences that could be clinically relevant, though their true significance requires evaluation against manual expert annotations. Inspection of the repository overlays for the five-subject benchmark shows that the largest errors occur along inferior frontal and temporal bone interfaces where BET’s deformable surface benefits from center-of-gravity initialization and geometric priors that NeuroCompass currently lacks. For context, modern deep learning skull-stripping models typically report 95th percentile Hausdorff distances in the low single-digit millimeter range on heterogeneous datasets,[3,4] underscoring that our current morphological prototype falls well short of state-of-the-art boundary accuracy.

### Fairness of the BET Comparison

BET was evaluated with default parameters and no dataset-specific tuning. Likewise, NeuroCompass hyperparameters were not optimized. The results should therefore be viewed as a single-parameter, single-site snapshot rather than a definitive performance assessment for either method.

### Limitations and Future Directions

Future work focuses on three concrete deliverables:

1. **Expanded validation**: extend benchmarking beyond the five pilot scans to the full SUDMEX CONN cohort plus public datasets with expert masks (LPBA40,[2] IBSR18,[20] BraTS[21]), and release anonymized statistics through the same analysis channel.
2. **Geometric refinements**: incorporate center-of-gravity seeding, conditional neck trimming, and small-scale deformable relaxations to reduce the inferior frontal/temporal HD95 spikes highlighted in the current overlays.
3. **Throughput experiments**: evaluate batched GPU execution and asynchronous I/O so that data remain on-device across sequential subjects, measuring speedups relative to the single-volume numbers reported here.

Releasing the full `neurocompass_core` repository—currently documented in the workspace as a placeholder—depends on completing these steps and securing peer-reviewed validation.

---

## Conclusions

This pilot study asked whether GPU frameworks can host a transparent morphological brain extractor without custom CUDA kernels. NeuroCompass matched BET on volumetric overlap (Dice 0.859, volume ratio 1.035) but exposed two critical limitations: boundary distances remain an order of magnitude worse than state-of-the-art tools, and single-volume latency mirrors BET because PyTorch overhead dominates when data cannot stay resident on the GPU. These results therefore constitute a technically transparent baseline rather than an accuracy benchmark.

The overall lesson is that readability and seamless integration with deep-learning code bases are attainable today, whereas boundary accuracy and throughput require additional geometric priors and batched execution. Until those improvements and expert-annotated validations arrive, we recommend treating NeuroCompass as an educational scaffold for reproducibility studies and keeping FSL BET or modern deep-learning skull strippers in production pipelines.

---

## Acknowledgments

We thank the FSL and PyTorch development communities and the contributors of the SUDMEX CONN dataset.

---

## References

1. Kalavathi P, Prasath VBS. Methods on skull stripping of MRI head scan images—a review. J Digit Imaging. 2016;29:365–379.  
2. Shattuck DW, Mirza M, Adisetiyo V, et al. Construction of a 3D probabilistic atlas of human cortical structures. Neuroimage. 2008;39:1064–1080.  
3. Isensee F, Schell M, Pflueger I, et al. Automated brain extraction of multisequence MRI using artificial neural networks. Hum Brain Mapp. 2019;40:4952–4964.  
4. Hoopes A, Mora JS, Dalca AV, Fischl B. SynthStrip: skull-stripping for any brain image. Neuroimage. 2022;260:119474.  
5. Smith SM. Fast robust automated brain extraction. Hum Brain Mapp. 2002;17:143–155.  
6. Ségonne F, Dale AM, Busa E, et al. A hybrid approach to the skull stripping problem in MRI. Neuroimage. 2004;22:1060–1075.  
7. Cox RW. AFNI: software for analysis and visualization of functional magnetic resonance neuroimages. Comput Biomed Res. 1996;29:162–173.  
8. Avants BB, Tustison NJ, Song G, et al. A reproducible evaluation of ANTs similarity metric performance in brain image registration. Neuroimage. 2011;54:2033–2044.  
9. Eklund A, Dufort P, Forsberg D, LaConte SM. Medical image processing on the GPU—past, present and future. Med Image Anal. 2013;17:1073–1094.  
10. Paszke A, Gross S, Massa F, et al. PyTorch: an imperative style, high-performance deep learning library. Adv Neural Inf Process Syst. 2019;32:8024–8035.  
11. Cardoso MJ, Li W, Brown R, et al. MONAI: an open-source framework for deep learning in healthcare. arXiv preprint arXiv:2211.02701. 2022.  
12. NVIDIA Corporation. cuCIM: RAPIDS GPU-accelerated imaging library. 2023. Available at: https://github.com/rapidsai/cucim.  
13. Soille P. Morphological Image Analysis: Principles and Applications. 2nd ed. Springer; 2003.  
14. Tustison NJ, Avants BB, Cook PA, et al. N4ITK: improved N3 bias correction. IEEE Trans Med Imaging. 2010;29:1310–1320.  
15. Ángeles-Valdez E, González-Orozco JC, Ramírez-Manzanares A, et al. SUDMEX CONN: a multidimensional cocaine use disorder dataset for neuroimaging connectivity research. Sci Data. 2022;9:363.  
16. Garza-Villarreal EA, Ángeles-Valdez E. SUDMEX CONN: the Mexican dataset of cocaine use disorder patients [dataset]. OpenNeuro; 2021. doi:10.18112/openneuro.ds003346.v1.1.2.  
17. Zou KH, Warfield SK, Bharatha A, et al. Statistical validation of image segmentation quality based on a spatial overlap index. Acad Radiol. 2004;11:178–189.  
18. Taha AA, Hanbury A. Metrics for evaluating 3D medical image segmentation: analysis, selection, and tool. BMC Med Imaging. 2015;15:29.  
19. Esteban O, Markiewicz CJ, Blair RW, et al. fMRIPrep: a robust preprocessing pipeline for functional MRI. Nat Methods. 2019;16:111–116.  
20. Internet Brain Segmentation Repository (IBSR). NITRC. Available at: https://www.nitrc.org/projects/ibsr. Accessed October 2025.  
21. Menze BH, Jakab A, Bauer S, et al. The multimodal brain tumor image segmentation benchmark (BRATS). IEEE Trans Med Imaging. 2015;34:1993–2024.

---

## Data and Code Availability

**Data Availability**: All neuroimaging data used in this study are publicly available from the OpenNeuro repository (dataset ds003346, SUDMEX CONN) at https://openneuro.org/datasets/ds003346 under the Creative Commons CC0 1.0 Universal License.

**Code and Reproducibility**: Analysis scripts, evaluation metrics, and reproducibility materials are publicly available at https://github.com/Ruri-jiale/neurocompass_preprint. This repository contains the workflows used to compute the reported metrics and figures, so that the experiments described here can be re-run on the same public dataset.

**Implementation Availability**: The research prototype used in this study—including the PyTorch and SciPy implementations synchronized with the analysis scripts—is under active development. Because the method has not yet undergone large-scale, expert-annotated validation, we adopt a staged public release strategy: Version 1 prioritizes methodological transparency (analysis scripts, configuration files, benchmark outputs), and a polished, production-ready `neurocompass_core` package will follow once predefined quality thresholds are satisfied.

**Competing Interests**: The author declares no competing interests.

**Ethics Statement**: This study used publicly available, de-identified neuroimaging data. No additional ethical approval was required.
