# Project Context: Breast Cancer PIA-IVIM Journal Submission

## What This Project Is
A two-stage physics-informed deep learning pipeline for IVIM parameter estimation from breast DW-MRI:
- **Stage 1**: Physics-Informed Autoencoder (MLP-PIA or CNN-PIA) — self-supervised, bi-exponential decoder
- **Stage 2**: U-Net Refiner — supervised spatial denoiser with tumor-weighted loss
- **Dataset**: 1000 VICTRE digital breast phantoms (600 train / 200 val / 200 test), 200×200 resolution
- **Key results**: 6.8× lower rRMSE than NLLS at SNR=10, 6,431× speedup

## Team
- **Ken Lew** — Research Lead (Breast DW-MRI IVIM Integration)
- **Sabya Chow** — PIVA Prostate MRI Group Lead / Collaborator

## Current Goal
Prepare this work for journal submission. The paper draft exists at `paper/PIA_IVIM_Paper.docx`.

## Current Status (Updated 2026-08-14)
- **Phase 1 (Critical Fixes)**: ✅ COMPLETE — evaluation pipeline built, 10 publication figures generated
- **Phase 2 (Improvements)**: Partially complete — training docs done, metrics justification pending
- **NLLS Evaluation**: Subset running in background for Wilcoxon tests
- **Key blocker**: Wilcoxon p-values require NLLS subset evaluation completion (~3.5 hours)

## Key Planning Documents
Always check these at the start of a session:
- `docs/PROGRESS.md` — Current status and what's been done
- `docs/JOURNAL_PLAN.md` — Master plan with all tasks toward submission
- `docs/TRAINING.md` — Hyperparameters and training documentation
- `docs/LIMITATIONS.md` — Limitations section draft for paper
- `docs/SESSION_LOG.md` — Chronological log of each work session

## Code Architecture (Resolved)
- CNN-PIA and UNetRefiner are now consolidated in `src/PIA.py`
- IVIM-NET baseline implemented in `src/ivim_net.py`
- Comprehensive evaluation in `src/evaluate_comprehensive.py`
- Per-parameter metrics via `rRMSE_per_param()` in `src/utils.py`

## Results Data
- `results/evaluation_detailed.json` — Full evaluation (5 DL methods + NLLS composite)
- `results/noise_evaluation_results_e2e.json` — Old format (with full NLLS data)
- `results/nlls_subset_results.json` — NLLS subset for statistical tests (generating)

## Publication Figures (10 in `figures/`)
1. rrmse_noise_total_full.png — Log-log all methods including NLLS
2. rrmse_noise_tumor_full.png — Log-log tumor region
3. rrmse_noise_total_zoom.png — Clinical noise range zoom
4. rrmse_noise_tumor_zoom.png — Tumor zoom
5. rrmse_per_parameter.png — f, Dt, D* breakdown
6. rrmse_comparison_table.png — Method comparison table
7. rrmse_param_table_sigma01.png — Per-parameter at σ=0.1
8. inference_time_table.png — Speed comparison
9. rrmse_boxplots.png — Distribution box plots
10. parameter_maps.png — Visual parameter map comparison

## Important Conventions
- b-values: [0, 5, 50, 100, 200, 500, 800, 1000] s/mm²
- Parameter ranges: f ∈ [0.05, 0.35], Dt ∈ [0.0007, 0.0015], D* ∈ [0.005, 0.060]
- Tissue mask value 8 = tumor, value 1 = air/background
- Data files use 4-digit zero-padded naming: `0001_IVIMParam.npy`
- All figures are B&W/grayscale for publication
