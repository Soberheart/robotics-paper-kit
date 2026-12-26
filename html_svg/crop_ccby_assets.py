"""crop_ccby_assets.py —— Deterministically crop clean, label-free real-robot frames from CC BY 4.0 refs.

All source figures reside in `../refs/` and are published under Creative Commons Attribution 4.0
International (CC BY 4.0) by North American robotics labs (see `../refs/README.md` and `README.md`
in this folder for full author & arXiv attribution).

Usage:
    python html_svg/crop_ccby_assets.py
"""
from __future__ import annotations

import math
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
REFS = HERE.parent / "refs"
OUT = HERE / "assets"

# (output_filename, relative_ref_path, (left, top, right, bottom), provenance_note)
CROPS: list[tuple[str, str, tuple[int, int, int, int], str]] = [
    # 1. Adaptive Compliance Policy (Hou et al., Stanford REAL Lab & TRI, arXiv:2410.09309v2, CC BY 4.0)
    (
        "acp_wipe_t1.png",
        "filmstrip/acp_fig8_wiping-comparison.png",
        (252, 86, 526, 410),
        "ACP Fig. 8 (Ours row, frame 1): UR5e + sponge tool initial upper contact on vase",
    ),
    (
        "acp_wipe_t2.png",
        "filmstrip/acp_fig8_wiping-comparison.png",
        (549, 86, 823, 410),
        "ACP Fig. 8 (Ours row, frame 2): UR5e + sponge tool mid-contour compliant tracking",
    ),
    (
        "acp_wipe_t3.png",
        "filmstrip/acp_fig8_wiping-comparison.png",
        (843, 86, 1117, 410),
        "ACP Fig. 8 (Ours row, frame 3): UR5e + sponge tool lower-curve completion",
    ),
    (
        "acp_vase_before.png",
        "filmstrip/acp_fig8_wiping-comparison.png",
        (1139, 86, 1417, 410),
        "ACP Fig. 8 (Before): Porcelain vase with blue dry-erase marker ink",
    ),
    (
        "acp_vase_clean.png",
        "filmstrip/acp_fig8_wiping-comparison.png",
        (1437, 86, 1715, 410),
        "ACP Fig. 8 (Ours After): Cleanly wiped porcelain vase",
    ),
    (
        "acp_workspace_vase.png",
        "teaser/acp_fig1_compliance-requirements.png",
        (882, 6, 1306, 446),
        "ACP Fig. 1 (Panel 3): Third-person UR5e + wrist RGB-D camera wiping workspace",
    ),
    (
        "acp_workspace_box.png",
        "teaser/acp_fig1_compliance-requirements.png",
        (6, 6, 418, 446),
        "ACP Fig. 1 (Panel 1): Third-person UR5e contact-rich box pivoting workspace",
    ),
    # 2. OpenVLA (Kim et al., Stanford IRIS/ILIAD & UC Berkeley BAIR, arXiv:2406.09246v3, CC BY 4.0)
    (
        "openvla_sink_obs.png",
        "pipeline/openvla_fig2_architecture.png",
        (40, 118, 280, 351),
        "OpenVLA Fig. 2 (Input Image): WidowX 250S wrist/overhead workspace RGB observation",
    ),
    # 3. 3D-ViTac (Huang et al., Columbia Manipulation Lab & MIT, arXiv:2410.24091v2, CC BY 4.0)
    (
        "vitac_single_grasp.png",
        "teaser/3d-vitac_fig1_teaser.png",
        (928, 58, 1238, 382),
        "3D-ViTac Fig. 1 (Panel i): Single tactile gripper lifting fragile object",
    ),
    (
        "vitac_bimanual_pan.png",
        "teaser/3d-vitac_fig1_teaser.png",
        (1498, 468, 1988, 700),
        "3D-ViTac Fig. 1 (Panel iv): Dual-arm cooperative skillet and spatula manipulation",
    ),
    (
        "vitac_table_pan.png",
        "filmstrip/3d-vitac_fig4_rollout.png",
        (6, 916, 392, 1148),
        "3D-ViTac Fig. 4 (Row 4 Init State): Tabletop skillet and toast setup",
    ),
    # 4. FACTR (Liu et al., CMU Pathak & Salakhutdinov Labs, arXiv:2502.17432v2, CC BY 4.0)
    (
        "factr_press_surface.png",
        "teaser/factr_fig1_teaser.jpg",
        (2016, 392, 2306, 586),
        "FACTR Fig. 1 (Unseen Object Generalization, Col 3 Row 1): Single Franka gripper pressing on flat plate",
    ),
    (
        "factr_bimanual_crate.png",
        "teaser/factr_fig1_teaser.jpg",
        (1248, 392, 1536, 586),
        "FACTR Fig. 1 (Unseen Object Generalization, Col 1 Row 1): Dual Franka arms pivoting crate",
    ),
    (
        "factr_bimanual_handover.png",
        "teaser/factr_fig1_teaser.jpg",
        (1248, 628, 1536, 822),
        "FACTR Fig. 1 (Unseen Object Generalization, Col 1 Row 2): Dual Franka arms cooperative block transfer",
    ),
]


def make_soft_masked_patch(
    src_img: Image.Image,
    focus_xy: tuple[float, float],
    suppress_xy: tuple[float, float],
    bg_rgb: tuple[int, int, int] = (234, 239, 243),
    voxel_step: int = 4,
     vignette_white: bool = False,
) -> Image.Image:
    """Create a deterministic soft-masked volumetric/spatial feature patch (for Fig. 2 & Fig. 4)."""
    w, h = src_img.size
    # Quantize slightly on a crisp voxel grid to visually convey tokenized 3D/spatial features
    small = src_img.resize((max(1, w // voxel_step), max(1, h // voxel_step)), Image.Resampling.BILINEAR)
    quant = small.resize((w, h), Image.Resampling.NEAREST).convert("RGB")
    px = quant.load()
    out = Image.new("RGB", (w, h), bg_rgb)
    opx = out.load()

    fx, fy = focus_xy[0] * w, focus_xy[1] * h
    sx, sy = suppress_xy[0] * w, suppress_xy[1] * h
    sigma_f = 0.34 * min(w, h)
    sigma_s = 0.24 * min(w, h)

    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            df2 = (x - fx) ** 2 + (y - fy) ** 2
            ds2 = (x - sx) ** 2 + (y - sy) ** 2
            wf = math.exp(-df2 / (2.0 * sigma_f * sigma_f))
            ws = math.exp(-ds2 / (2.0 * sigma_s * sigma_s))
            alpha = max(0.08, min(1.0, 0.22 + 0.88 * wf - 0.65 * ws))
            if vignette_white:
                # Softly fade outer edges into pure white canvas like volumetric point-cloud renders
                ex = min(x / (0.12 * w), (w - 1 - x) / (0.12 * w), 1.0)
                ey = min(y / (0.12 * h), (h - 1 - y) / (0.12 * h), 1.0)
                edge = max(0.0, min(1.0, ex * ey))
                alpha *= edge
            nr = int(round(bg_rgb[0] * (1.0 - alpha) + r * alpha))
            ng = int(round(bg_rgb[1] * (1.0 - alpha) + g * alpha))
            nb = int(round(bg_rgb[2] * (1.0 - alpha) + b * alpha))
            opx[x, y] = (nr, ng, nb)
    return out


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # Remove obsolete dimmed assets from previous kit version if present
    for old_dim in ("acp_workspace_vase_dim62.png", "acp_workspace_box_dim62.png", "acp_wipe_drift.png", "factr_franka_tray.png"):
        (OUT / old_dim).unlink(missing_ok=True)

    for out_name, rel_src, box, note in CROPS:
        src_path = REFS / rel_src
        if not src_path.exists():
            raise FileNotFoundError(f"Missing CC BY 4.0 source image: {src_path}")
        with Image.open(src_path) as im:
            rgb = im.convert("RGB")
            crop = rgb.crop(box)
            dst = OUT / out_name
            crop.save(dst, format="PNG", optimize=True)
            print(f"Saved {dst.relative_to(HERE.parent)} ({crop.width}x{crop.height} px) <- {note}")

    # Generate deterministic soft-masked spatial representation patches for Fig. 2 (Pipeline)
    with Image.open(OUT / "acp_workspace_vase.png") as vase_im:
        p_target = make_soft_masked_patch(
            vase_im, focus_xy=(0.38, 0.56), suppress_xy=(0.74, 0.25), bg_rgb=(232, 237, 241), voxel_step=5
        )
        p_target.save(OUT / "acp_spatial_target.png", format="PNG", optimize=True)
        p_context = make_soft_masked_patch(
            vase_im, focus_xy=(0.72, 0.30), suppress_xy=(0.36, 0.60), bg_rgb=(232, 237, 241), voxel_step=5
        )
        p_context.save(OUT / "acp_spatial_context.png", format="PNG", optimize=True)
        print(f"Saved spatial soft-mask patches ({p_target.width}x{p_target.height} px)")

    # Generate deterministic soft-masked multi-timestep patches on white canvas for Fig. 4 (Qualitative Vis)
    vis_specs = [
        ("acp_wipe_t1.png", (0.46, 0.32), (0.20, 0.72), (0.72, 0.52), (0.42, 0.28)),
        ("acp_wipe_t2.png", (0.40, 0.48), (0.76, 0.26), (0.70, 0.56), (0.35, 0.46)),
        ("acp_wipe_t3.png", (0.36, 0.68), (0.76, 0.28), (0.68, 0.64), (0.33, 0.68)),
    ]
    for idx, (fname, f1, s1, f2, s2) in enumerate(vis_specs, 1):
        with Image.open(OUT / fname) as frame_im:
            m1 = make_soft_masked_patch(
                frame_im, focus_xy=f1, suppress_xy=s1, bg_rgb=(255, 255, 255), voxel_step=4, vignette_white=True
            )
            m2 = make_soft_masked_patch(
                frame_im, focus_xy=f2, suppress_xy=s2, bg_rgb=(255, 255, 255), voxel_step=4, vignette_white=True
            )
            m1.save(OUT / f"acp_vis_branch1_t{idx}.png", format="PNG", optimize=True)
            m2.save(OUT / f"acp_vis_branch2_t{idx}.png", format="PNG", optimize=True)
    print("Saved 6 multi-timestep spatial aligner patches for Fig. 4")


if __name__ == "__main__":
    main()
