# Session Log

---

## Session 1 — 2026-08-11

**Duration**: ~2 hours
**Focus**: Exploration, assessment, project setup, and critical gap implementation

### What We Did
1. **Full repository exploration** — read all source files, results, figures, README, DESIGN.md
2. **Created comprehensive repo overview** — architecture, data, results, publication assets
3. **Journal readiness assessment** — identified 4 critical gaps, 5 important improvements, 4 nice-to-haves
4. **Set up multi-session project structure** — `.agents/rules/`, `docs/` planning docs
5. **Implemented all 5 components** to address critical gaps:
   - **Code consolidation**: CNN_PIA + UNetRefiner into `src/PIA.py`, cleaned figure scripts (~105 lines of duplication removed)
   - **Comprehensive evaluation**: `evaluate_comprehensive.py` with per-patient stats, per-parameter rRMSE, Wilcoxon tests
   - **IVIM-NET baseline**: `ivim_net.py` (IVIM_NET + IVIM_NEToptim) + `train_ivim_net.py`
   - **Updated figures**: Error bands, IVIM-NET line, per-parameter 3-panel figure, updated tables
   - **Limitations draft**: `docs/LIMITATIONS.md` with full academic prose

### Files Created (7)
- `src/ivim_net.py` — IVIM-NET baseline models
- `src/train_ivim_net.py` — Training script for IVIM-NEToptim
- `src/evaluate_comprehensive.py` — Comprehensive evaluation with stats
- `figures/plot_per_parameter.py` — Per-parameter rRMSE figure
- `docs/LIMITATIONS.md` — Limitations section draft
- `.agents/rules/project-context.md` — Agent context
- `docs/JOURNAL_PLAN.md`, `PROGRESS.md`, `SESSION_LOG.md`, `NOTES.md`

### Files Modified (5)
- `src/PIA.py` — Added CNN_PIA, ResBlock, UNetRefiner (118→282 lines)
- `src/utils.py` — Added rRMSE_per_param() function
- `figures/benchmark_inference.py` — Imports from PIA, fixed NLLS n_runs
- `figures/plot_paper_figures.py` — Imports from PIA
- `figures/plot_noise_clean.py` — Error bands, IVIM-NET, dual-format data
- `figures/plot_tables.py` — Per-parameter, mean±std, IVIM-NET

### Verification
- All checkpoints load: MLP-PIA (964K), CNN-PIA (189K), UNetRefiner (3.49M)
- All imports work across all modules
- IVIM-NEToptim instantiates (740 params)

### Open for Next Session
- **Train IVIM-NET**: `python train_ivim_net.py` (needs GPU time)
- **Run full evaluation**: `python evaluate_comprehensive.py` (needs hours)
- **Generate new figures** from detailed evaluation results
- Integrate Limitations text into paper manuscript (.docx)
- Begin Phase 2 improvements (cross-validation, metric justification, etc.)

---

## Session 2 — 2026-08-18

**Duration**: ~30 minutes active (+ background NLLS job running ~5 hrs)
**Focus**: Full DL evaluation, figure generation, NLLS launch

### What We Did
1. **Fixed `evaluate_comprehensive.py`** — data path bug (`../data/test/` → `../data/`, patient prefix fix)
2. **Launched NLLS subset evaluation** — background process resuming from 9/120, running ~3 min/patient
3. **Ran full 200-patient DL evaluation** — 12 noise levels × 5 methods (MLP, CNN, MLP+Ref, CNN+Ref, IVIM-NET) on GPU
   - Output: `results/evaluation_detailed.json` (200 patients × 12 noise × 8 metrics × per-patient scores)
4. **Updated noise plots** — Added NLLS overlay from old results, ±1 SD error bands for all DL methods
5. **Regenerated all 10+ publication figures**:
   - `rrmse_noise_total_full.png` / `rrmse_noise_tumor_full.png` — log-log with NLLS divergence
   - `rrmse_noise_total_zoom.png` / `rrmse_noise_tumor_zoom.png` — clinical range with annotations
   - `rrmse_per_parameter.png` — 3-panel (f, Dt, D*) with error bands
   - `rrmse_boxplots.png` — distribution across patients at 3 noise levels
   - `rrmse_comparison_table.png` — mean ± std per-parameter at 4 noise levels
   - `rrmse_param_table_sigma01.png` — per-parameter at SNR 10 with bold best
   - `parameter_maps.png` — qualitative comparison maps
6. **Updated project docs** — PROGRESS.md, JOURNAL_PLAN.md

### Key Findings
- **CNN-PIA + Refiner** is the best method: lowest composite rRMSE (0.63 ± 0.045 at σ=0.02), most stable across noise levels
- **CNN-PIA** has the best per-parameter f estimation (0.071 ± 0.021 at SNR 10) — the refiner slightly worsens f but dramatically improves Dt
- **IVIM-NET** is the worst DL method (~0.94 composite), only marginally better than raw MLP/CNN without refinement
- **NLLS diverges catastrophically** above σ=0.05 (rRMSE > 1.1 at SNR 20, > 20 at SNR 5)

### Open for Next Session
- **NLLS subset evaluation** completes (~4-5 hrs) → run Wilcoxon tests → add significance markers
- Integrate limitations text + updated figures into paper manuscript (.docx)
- Phase 3: Bland-Altman plots, training curves, LaTeX conversion
- Consider SSIM/MAE metrics as additional evaluation

---

<!-- 
## Session N — YYYY-MM-DD

**Duration**: 
**Focus**: 

### What We Did

### Key Findings

### Decisions Made

### Open for Next Session

---
-->
