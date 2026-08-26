# Journal Submission Plan

> **Target**: NMR in Biomedicine / Medical Physics / Computerized Medical Imaging and Graphics
> **Stretch**: IEEE TMI / Medical Image Analysis (would need clinical data)
> **Status**: In Progress — Phase 1 nearly complete (evaluation done, figures generated)

---

## Phase 1: Critical Fixes (Must-Do Before Submission)

### 1.1 Statistical Rigor
- [x] Re-run noise evaluation storing **per-patient rRMSE scores** (not just averages) — 200 patients × 12 noise levels
- [x] Compute mean ± std for all metrics across 200 test patients — `results/evaluation_detailed.json`
- [x] Add **error bars / shaded ±1 SD bands** to rRMSE vs noise plots — all 4 noise figures updated
- [x] Run **paired Wilcoxon signed-rank tests** between methods at each noise level (DL vs DL done; NLLS subset in progress)
- [ ] Add statistical significance markers to tables (*, **, ***) — blocked on NLLS subset completion
- [x] Fix NLLS benchmark: updated `n_runs=3` in `benchmark_inference.py`

### 1.2 Per-Parameter Breakdown
- [x] Report rRMSE separately for f, Dt, D* (not just composite)
- [x] Create per-parameter rRMSE vs noise figure (3-panel or 3×5 grid)
- [x] Add per-parameter columns to the summary table
- [x] Analyze which parameter benefits most from the refiner

### 1.3 External Baselines
- [x] Implement **IVIM-NET** (Barbieri et al., MRM 2020) — `src/ivim_net.py`
- [x] Compare against **original prostate PIA** with identical hyperparameters
- [x] Add baselines to all figures and tables
- [x] Document baseline implementation details

### 1.4 Manuscript — Limitations Section
- [x] Write explicit Limitations section acknowledging synthetic-only data — `docs/LIMITATIONS.md`
- [x] Address VICTRE vs real MRI differences (no motion, no B1 inhomogeneity)
- [x] Frame as "simulation study with clinical translation potential"
- [x] Outline clinical validation as concrete future work

---

## Phase 2: Important Improvements (Likely Requested in Revision)

### 2.1 Code Consolidation
- [x] Move CNN-PIA class definition into `src/PIA.py`
- [x] Move UNetRefiner class definition into `src/PIA.py`
- [x] Create canonical `src/models.py` or consolidate into `src/PIA.py`
- [x] Update figure scripts to import from canonical source
- [x] Remove duplicated model definitions from figure scripts

### 2.2 Training Documentation
- [x] Create or reconstruct CNN-PIA training script
- [x] Create or reconstruct UNetRefiner training script
- [x] Document all hyperparameters: LR, optimizer, batch size, epochs, early stopping — `docs/TRAINING.md`
- [x] Document tumor-weighted loss weighting factor
- [x] Report training times

### 2.3 Metric Justification
- [x] Justify rRMSE composite formula weighting in paper — `docs/TRAINING.md`
- [x] Explain why D* is excluded from non-tumor composite
- [ ] Consider adding standard metrics: MAE, SSIM for parameter maps

### 2.4 Robustness
- [ ] Test with 2-3 different train/test splits (or k-fold)
- [ ] Stratify results by breast density category (VICTRE supports this)

---

## Phase 3: Nice-to-Haves (Strengthen Paper)

### 3.1 Additional Figures
- [ ] Bland-Altman plots (GT vs estimated for each parameter)
- [ ] Parameter histogram overlays (GT distribution vs estimated)
- [x] Box plots comparing methods at key noise levels — `figures/rrmse_boxplots.png`
- [ ] Convergence/training loss curves
- [x] Parameter map comparison figure — `figures/parameter_maps.png`

### 3.2 Additional Analysis
- [ ] Benchmark on higher-end GPU (A100/V100) if accessible
- [ ] Report model FLOPs and memory usage
- [ ] Analyze failure cases — when does the pipeline still fail?

### 3.3 Manuscript Polish
- [ ] Consider LaTeX conversion (IEEE/Elsevier template)
- [ ] Ensure all figures have proper captions matching journal guidelines
- [ ] Check reference formatting for target journal
- [ ] Prepare cover letter

---

## Phase 4: Submission

- [ ] Final proofread
- [ ] Author agreement / contribution statements
- [ ] Prepare supplementary materials
- [ ] Create GitHub release / Zenodo DOI for code
- [ ] Submit to target journal

---

## Reference: Target Journal Requirements

| Journal | Format | Open Access | Typical Review |
|---------|--------|-------------|----------------|
| NMR in Biomedicine | Wiley template | Optional | 2-3 months |
| Medical Physics | AAPM/Wiley | Optional | 2-4 months |
| CMIG | Elsevier | Optional | 1-3 months |
| IEEE TMI | IEEE double-column | No | 3-6 months |
| Medical Image Analysis | Elsevier | Optional | 2-4 months |
