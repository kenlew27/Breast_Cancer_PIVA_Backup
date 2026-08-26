# Progress Tracker

> **Last Updated**: 2026-08-18 (Session 2)
> **Overall Status**: 🟡 Pre-submission — Phase 1 nearly complete, NLLS subset running

---

## Current Phase: Phase 1 — Critical Fixes

### Completion Summary

| Phase | Status | Progress |
|-------|--------|----------|
| Phase 1: Critical Fixes | 🟡 In Progress | 13 / 14 tasks (NLLS significance markers pending) |
| Phase 2: Important Improvements | 🟢 Mostly Done | 10 / 12 tasks |
| Phase 3: Nice-to-Haves | 🟡 Partial | 3 / 10 tasks |
| Phase 4: Submission | 🔴 Not Started | 0 / 5 tasks |

### What's Done ✅
- [x] Repository exploration and context mapping
- [x] Journal readiness assessment (4 critical gaps identified)
- [x] Master plan created (`docs/JOURNAL_PLAN.md`)
- [x] Multi-session project structure set up
- [x] Agent context rules created for session persistence
- [x] **Session 1**: Code consolidation, IVIM-NET baseline, comprehensive eval script, figures
- [x] **Session 2**: Full 200-patient DL evaluation (12 noise levels × 5 methods)
- [x] **Session 2**: Error bands on all noise plots, NLLS overlay from old results
- [x] **Session 2**: Per-parameter tables (mean ± std), boxplots, parameter maps
- [x] **Session 2**: Fixed `evaluate_comprehensive.py` data path bug

### What's In Progress 🔄
- [/] **NLLS subset evaluation**: 11/120 patient-noise combos done (~4-5 hrs remaining)

### What's Next 🎯
- [ ] NLLS subset completes → Wilcoxon significance tests → significance markers in tables
- [ ] Integrate limitations text + new figures into paper manuscript (.docx)
- [ ] Begin Phase 3 improvements (Bland-Altman plots, training curves, etc.)

### Blockers / Open Questions ❓
- Which journal are we targeting? (Affects formatting, scope requirements)
- Is clinical data available or obtainable? (Would unlock top-tier venues)

---

## Quick Links

| Document | Purpose |
|----------|---------|
| [JOURNAL_PLAN.md](JOURNAL_PLAN.md) | Full task list with all phases |
| [SESSION_LOG.md](SESSION_LOG.md) | Detailed notes from each session |
| [Paper draft](../paper/PIA_IVIM_Paper.docx) | Current manuscript |
| [Results: detailed](../results/evaluation_detailed.json) | Full 200-patient per-method evaluation |
| [Results: noise](../results/noise_evaluation_results_e2e.json) | Quantitative evaluation data (legacy) |
| [Results: timing](../results/inference_timing.json) | Inference speed benchmarks |
| [Results: NLLS subset](../results/nlls_subset_results.json) | NLLS per-patient scores (in progress) |
