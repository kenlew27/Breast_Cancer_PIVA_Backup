# Notes & Ideas

> Scratchpad for observations, ideas, and things to remember across sessions.

---

## Architecture Notes

- **MLP-PIA**: 5-layer MLP encoder [8→32→64→128→256→512] + 3 predictor heads. Defined in `src/PIA.py`.
- **CNN-PIA**: 4-layer Conv2d encoder [8→64→64→128→64] + 1×1 conv heads. **NOT in src/** — only in figure scripts.
- **UNetRefiner**: 3-level encoder-decoder, ResBlocks with GroupNorm, 3.49M params. **NOT in src/** — only in figure scripts.
- Bounded activations: `mean ± delta * tanh(·)` — clever way to enforce biophysical constraints.

## Dataset Notes

- VICTRE cases have different breast densities — could stratify results by density category
- Tissue mask value `8` = tumor, `1` = air — all other values are normal tissue types
- k-space data is complex — magnitude is obtained via 2D iFFT
- Pre-computed estimates (`_NoisyEstimate.npy`, `_NoisyEstimateCNN.npy`) exist for all patients

## Metric Notes

- rRMSE composite formula (utils.py L54): `z = (R_f_t + R_Dt_t + R_Ds_t)/3 + (R_f_nt + R_Dt_nt)/2`
  - Tumor: averages all 3 params equally
  - Non-tumor: averages only f and Dt (D* excluded!)
  - This is from the AAPM competition — should cite/justify
- `is_f=True` flag normalizes by sqrt(N) instead of sqrt(sum(y²)) — because f is dimensionless

## Literature to Review

- Barbieri et al., "Deep learning how to fit an intravoxel incoherent motion model to diffusion-weighted MRI," MRM 2020 (IVIM-NET)
- Kaandorp et al., "Improved unsupervised physics-informed deep learning for intravoxel incoherent motion modeling," MRM 2021
- Gundogdu et al., original PIA-IVIM (upstream reference)
- VICTRE platform papers for proper dataset citation

## Ideas for Future Work (mention in paper)

- Extend to 3D volumetric processing
- Transfer learning from synthetic → clinical data
- Multi-b-value protocol optimization
- Uncertainty quantification (Monte Carlo dropout or ensemble)
