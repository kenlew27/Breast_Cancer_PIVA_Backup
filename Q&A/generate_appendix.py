"""
Generate clean Appendix PowerPoint — Red & White, text-driven, diagrams only where essential.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(SCRIPT_DIR, "Appendix_Slides.pptx")
IMG_MLP_CNN = os.path.join(SCRIPT_DIR, "mlp_vs_cnn_comparison.jpg")
IMG_PIPELINE = os.path.join(SCRIPT_DIR, "pipeline_overview.jpg")

# ── Colors ─────────────────────────────────────────────────────────────
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
NEAR_WHITE = RGBColor(0xF5, 0xF5, 0xF5)
MID_GRAY   = RGBColor(0x9E, 0x9E, 0x9E)
TEXT_GRAY  = RGBColor(0x6B, 0x6B, 0x6B)
DARK       = RGBColor(0x2C, 0x2C, 0x2C)
RED        = RGBColor(0xC8, 0x2B, 0x2B)
RED_LIGHT  = RGBColor(0xF9, 0xEE, 0xEE)
RED_DARK   = RGBColor(0x9B, 0x1D, 0x1D)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
TOTAL = 8

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H

# ── Helpers ────────────────────────────────────────────────────────────

def bg(slide):
    fill = slide.background.fill; fill.solid(); fill.fore_color.rgb = WHITE

def bar(slide, left, top, w, h, color=RED):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background()

def box(slide, left, top, w, h, color=NEAR_WHITE):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = color; s.line.fill.background()

def t(slide, l, tp, w, h, text, sz=18, c=DARK, bold=False, font="Calibri",
      align=PP_ALIGN.LEFT, spacing=1.15):
    tb = slide.shapes.add_textbox(l, tp, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text
    p.font.size = Pt(sz); p.font.color.rgb = c; p.font.bold = bold
    p.font.name = font; p.alignment = align; p.line_spacing = spacing
    p.space_after = Pt(0); p.space_before = Pt(0)
    return tb

def bullets(slide, l, tp, w, h, lines, sz=16, c=DARK, spacing=1.55, font="Calibri"):
    tb = slide.shapes.add_textbox(l, tp, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, ln in enumerate(lines):
        if isinstance(ln, str):
            txt, bold, clr = ln, False, c
        else:
            txt, bold, clr = ln
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = txt; p.font.size = Pt(sz); p.font.color.rgb = clr
        p.font.bold = bold; p.font.name = font; p.alignment = PP_ALIGN.LEFT
        p.line_spacing = spacing; p.space_after = Pt(1)
    return tb

def header(slide, title, n):
    bar(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.05))
    t(slide, Inches(0.8), Inches(0.3), Inches(1.5), Inches(0.25),
      "APPENDIX", sz=9, c=RED, bold=True)
    t(slide, Inches(0.8), Inches(0.55), Inches(11), Inches(0.6),
      title, sz=30, c=DARK, bold=True)
    bar(slide, Inches(0.8), Inches(1.15), Inches(1.4), Inches(0.04))
    t(slide, Inches(12.2), Inches(7.05), Inches(1.0), Inches(0.3),
      f"{n} / {TOTAL}", sz=10, c=MID_GRAY, align=PP_ALIGN.RIGHT)


# ═══════════════════════════════════════════════════════════════════════
#  1 — Title
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
bar(s, Inches(0), Inches(0), SLIDE_W, Inches(0.05))
t(s, Inches(0), Inches(2.6), SLIDE_W, Inches(0.9),
  "Appendix", sz=52, c=DARK, bold=True, align=PP_ALIGN.CENTER)
bar(s, Inches(5.9), Inches(3.5), Inches(1.5), Inches(0.04))
t(s, Inches(0), Inches(3.8), SLIDE_W, Inches(0.5),
  "Technical Deep-Dives  &  Architecture Details", sz=18, c=TEXT_GRAY, align=PP_ALIGN.CENTER)
bar(s, Inches(0), Inches(7.45), SLIDE_W, Inches(0.05))
t(s, Inches(12.2), Inches(7.05), Inches(1.0), Inches(0.3),
  f"1 / {TOTAL}", sz=10, c=MID_GRAY, align=PP_ALIGN.RIGHT)


# ═══════════════════════════════════════════════════════════════════════
#  2 — IVIM Signal Physics
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "IVIM Bi-Exponential Signal Physics", 2)

# Equation
box(s, Inches(0.8), Inches(1.5), Inches(11.7), Inches(0.9), RED_LIGHT)
t(s, Inches(1.1), Inches(1.6), Inches(11.0), Inches(0.6),
  "S(b) / S(0)  =  (1 - f) * exp(-b * Dt)  +  f * exp(-b * D*)",
  sz=22, c=RED_DARK, bold=True, font="Consolas", align=PP_ALIGN.CENTER)

bullets(s, Inches(0.8), Inches(2.8), Inches(11.0), Inches(4.2), [
    ("What is IVIM?", True, RED),
    ("Intravoxel Incoherent Motion models the MRI signal as a sum of two exponential decays,", False, DARK),
    ("separating true tissue diffusion from blood microcirculation - without contrast dye injection.", False, DARK),
    ("", False, DARK),
    ("The three IVIM parameters:", True, RED),
    ("f   (Perfusion Fraction)       Blood volume fraction in capillaries            Range: 0.05 - 0.35", False, DARK),
    ("Dt  (Tissue Diffusivity)        True extravascular water diffusion              Range: 0.0007 - 0.0015  mm\u00b2/s", False, DARK),
    ("D*  (Pseudo-Diffusivity)      Capillary blood microcirculation                 Range: 0.005 - 0.060  mm\u00b2/s", False, DARK),
    ("", False, DARK),
    ("Acquisition:", True, RED),
    ("8 b-value DW-MRI acquisitions:  b = [0,  5,  50,  100,  200,  500,  800,  1000]  s/mm\u00b2", False, DARK),
    ("", False, DARK),
    ("The problem:", True, RED),
    ("Classical NLLS curve-fitting is extremely noise-sensitive, spatially incoherent,", False, DARK),
    ("and takes ~187 seconds per slice on CPU.  Our deep learning pipeline solves all three issues.", False, DARK),
], sz=15, spacing=1.35)


# ═══════════════════════════════════════════════════════════════════════
#  3 — How CNNs Work
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "How Convolutional Neural Networks Work", 3)

bullets(s, Inches(0.8), Inches(1.5), Inches(11.0), Inches(5.5), [
    ("Core idea:", True, RED),
    ("A small learnable filter (e.g. 3x3 kernel) slides across the image, computing", False, DARK),
    ("a weighted sum at each position. This extracts local spatial patterns like edges,", False, DARK),
    ("textures, and gradients that individual pixels cannot represent.", False, DARK),
    ("", False, DARK),
    ("Key properties:", True, RED),
    ("  -  Parameter sharing:  the same filter is applied everywhere, so the network", False, DARK),
    ("     learns features regardless of where they appear in the image", False, DARK),
    ("  -  Spatial hierarchy:  stacking layers builds increasingly abstract features", False, DARK),
    ("     (edges  ->  shapes  ->  tissue structures  ->  lesion boundaries)", False, DARK),
    ("  -  Spatial preservation:  with padding=1, the output keeps the same H x W", False, DARK),
    ("     dimensions as the input - critical for pixel-aligned parameter maps", False, DARK),
    ("", False, DARK),
    ("Why CNNs for IVIM?", True, RED),
    ("  -  Neighboring breast tissue voxels share similar biophysical properties", False, DARK),
    ("  -  Convolutions act as a learnable spatial regularizer, smoothing noise artifacts", False, DARK),
    ("  -  Entire 200x200 slice processed in one forward pass (no voxel-by-voxel loop)", False, DARK),
], sz=15, spacing=1.35)


# ═══════════════════════════════════════════════════════════════════════
#  4 — How We Modified PIA with CNN  (diagram here adds value)
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "How We Modified PIA with CNN", 4)

# Diagram — this one genuinely clarifies the MLP->CNN change
if os.path.exists(IMG_MLP_CNN):
    s.shapes.add_picture(IMG_MLP_CNN, Inches(0.4), Inches(1.45), width=Inches(12.5))

# Clean summary strip at bottom
box(s, Inches(0.8), Inches(5.6), Inches(11.7), Inches(1.7), NEAR_WHITE)
bullets(s, Inches(1.1), Inches(5.65), Inches(11.0), Inches(1.6), [
    ("Key changes:", True, RED),
    ("  -  Encoder:  fully-connected layers  ->  2D Conv2d layers with 3x3 kernels", False, DARK),
    ("  -  Input:  single voxel vector (8,)  ->  full 2D spatial slice (8, 200, 200)", False, DARK),
    ("  -  Bounding:  mean +/- delta * tanh(x)  ->  min + range * sigmoid(x)", False, DARK),
    ("  -  Parameters:  ~411K  ->  ~189K  (54% fewer, better generalization)", False, DARK),
], sz=14, spacing=1.35)


# ═══════════════════════════════════════════════════════════════════════
#  5 — How U-Net Works
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "How the U-Net Spatial Refiner Works", 5)

bullets(s, Inches(0.8), Inches(1.5), Inches(11.0), Inches(5.5), [
    ("What is a U-Net?", True, RED),
    ("An encoder-decoder architecture shaped like the letter U, designed for", False, DARK),
    ("dense pixel-wise prediction tasks in medical imaging.", False, DARK),
    ("", False, DARK),
    ("Encoder (downsampling):", True, RED),
    ("  -  Progressively reduces spatial resolution via MaxPool while increasing channel depth", False, DARK),
    ("  -  Captures multi-scale context:  fine textures  ->  coarse anatomical structures", False, DARK),
    ("  -  ResBlock(3->64)  ->  ResBlock(64->128)  ->  ResBlock(128->256)  ->  Bottleneck(256->256)", False, TEXT_GRAY),
    ("", False, DARK),
    ("Decoder (upsampling):", True, RED),
    ("  -  Bilinear upsampling restores spatial resolution back to original H x W", False, DARK),
    ("  -  Skip connections concatenate encoder features at each level,", False, DARK),
    ("     combining high-res spatial detail with semantically rich deep features", False, DARK),
    ("  -  ResBlock(512->128)  ->  ResBlock(256->64)  ->  ResBlock(128->64)  ->  1x1 Conv(64->3)", False, TEXT_GRAY),
    ("", False, DARK),
    ("Our configuration:", True, RED),
    ("  -  3.49M parameters  |  Input: 3-channel parameter maps (f, Dt, D*)  |  Output: refined maps", False, DARK),
    ("  -  ResBlock = 2x Conv2d(3x3) + GroupNorm + LeakyReLU + learned 1x1 shortcut", False, DARK),
    ("  -  Trained with tumor-weighted MSE loss to preserve malignant lesion boundaries", False, DARK),
], sz=15, spacing=1.3)


# ═══════════════════════════════════════════════════════════════════════
#  6 — Physics-Informed Bounded Activations
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "Physics-Informed Bounded Activations", 6)

bullets(s, Inches(0.8), Inches(1.5), Inches(11.0), Inches(5.5), [
    ("The problem:", True, RED),
    ("Standard neural networks can output any real number. For medical parameters,", False, DARK),
    ("non-physical values (e.g. negative diffusion) are clinically meaningless.", False, DARK),
    ("", False, DARK),
    ("Our solution:  embed biophysical bounds directly in the architecture.", True, RED),
    ("", False, DARK),
    ("MLP-PIA bounding:", True, RED),
    ("  output  =  mean  +/-  delta * tanh(x)", False, DARK),
    ("  tanh squashes any input to [-1, +1],  so output is always in [mean - delta,  mean + delta]", False, TEXT_GRAY),
    ("", False, DARK),
    ("CNN-PIA bounding:", True, RED),
    ("  output  =  min  +  range * sigmoid(x)", False, DARK),
    ("  sigmoid squashes any input to [0, 1],  so output is always in [min,  min + range]", False, TEXT_GRAY),
    ("", False, DARK),
    ("Enforced parameter ranges:", True, RED),
    ("  f   in  [0.05,  0.35]          Dt  in  [0.0007,  0.0015]          D*  in  [0.005,  0.060]", False, DARK),
    ("", False, DARK),
    ("It is architecturally impossible for the network to produce estimates", True, DARK),
    ("outside biophysical bounds.  No post-hoc clipping or penalty loss needed.", True, DARK),
], sz=15, spacing=1.3)


# ═══════════════════════════════════════════════════════════════════════
#  7 — Full Pipeline  (diagram here adds value)
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "Full Two-Stage Pipeline", 7)

if os.path.exists(IMG_PIPELINE):
    s.shapes.add_picture(IMG_PIPELINE, Inches(0.4), Inches(1.45), width=Inches(12.5))

# Two-column summary
box(s, Inches(0.8), Inches(5.65), Inches(5.5), Inches(1.5), RED_LIGHT)
bar(s, Inches(0.8), Inches(5.65), Inches(0.08), Inches(1.5))
bullets(s, Inches(1.15), Inches(5.65), Inches(5.0), Inches(1.5), [
    ("Stage 1:  Physics-Informed Autoencoder", True, RED),
    ("  Self-supervised (no ground-truth needed)", False, DARK),
    ("  Physics decoder enforces signal model", False, DARK),
    ("  Loss = MSE(reconstructed, input signal)", False, DARK),
], sz=13, spacing=1.3)

box(s, Inches(7.0), Inches(5.65), Inches(5.5), Inches(1.5), RED_LIGHT)
bar(s, Inches(7.0), Inches(5.65), Inches(0.08), Inches(1.5))
bullets(s, Inches(7.35), Inches(5.65), Inches(5.0), Inches(1.5), [
    ("Stage 2:  U-Net Spatial Refiner", True, RED),
    ("  Supervised (ground-truth parameters)", False, DARK),
    ("  Multi-scale spatial denoising", False, DARK),
    ("  Tumor-weighted loss for lesion fidelity", False, DARK),
], sz=13, spacing=1.3)


# ═══════════════════════════════════════════════════════════════════════
#  8 — Training Configuration
# ═══════════════════════════════════════════════════════════════════════
s = prs.slides.add_slide(prs.slide_layouts[6]); bg(s)
header(s, "Training Configuration", 8)

models = [
    ("MLP-PIA", [
        "Self-supervised  (signal reconstruction loss)",
        "~411K parameters",
        "5-layer MLP:  [8 -> 32 -> 64 -> 128 -> 256 -> 512]",
        "3 prediction heads  (512 -> 512 -> 1)",
        "Adam optimizer,  lr = 3e-4",
        "500 epochs,  voxel-wise input (8,)",
    ]),
    ("CNN-PIA", [
        "Self-supervised  (signal reconstruction loss)",
        "~189K parameters",
        "4-layer Conv2d:  [8 -> 64 -> 64 -> 128 -> 64]",
        "3 x Conv2d(1x1) prediction heads",
        "Adam optimizer,  lr = 3e-4",
        "500 epochs,  2D slice input (8, 200, 200)",
    ]),
    ("U-Net Refiner", [
        "Supervised  (tumor-weighted MSE loss)",
        "~3.49M parameters",
        "3-level ResBlock encoder-decoder",
        "1x1 Conv(64 -> 3) output layer",
        "Adam optimizer,  lr = 1e-4",
        "200 epochs + end-to-end fine-tuning",
    ]),
]

for i, (name, items) in enumerate(models):
    x = 0.8 + i * 4.1
    box(s, Inches(x), Inches(1.5), Inches(3.7), Inches(0.55), RED)
    t(s, Inches(x), Inches(1.55), Inches(3.7), Inches(0.45),
      name, sz=18, c=WHITE, bold=True, align=PP_ALIGN.CENTER)
    bullets(s, Inches(x + 0.15), Inches(2.2), Inches(3.4), Inches(3.8),
            [f"  {item}" for item in items], sz=13, c=DARK, spacing=1.55)

# Dataset bar
box(s, Inches(0.8), Inches(6.85), Inches(11.7), Inches(0.4), RED_LIGHT)
t(s, Inches(0), Inches(6.88), SLIDE_W, Inches(0.35),
  "Dataset: 1000 VICTRE breast phantoms   |   200x200 px   |   8 b-values   |   "
  "Train: 1-600  /  Val: 601-800  /  Test: 801-1000   |   GPU: Quadro T2000",
  sz=11, c=RED_DARK, align=PP_ALIGN.CENTER)


# ═══════════════════════════════════════════════════════════════════════
prs.save(OUT_PATH)
print(f"\n[OK] Saved: {OUT_PATH}")
print(f"  {TOTAL} slides")
