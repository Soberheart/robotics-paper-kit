"""fetch_refs.py —— 下载规范第 7.1 节用到的参考图

默认只下载许可允许再分发的图（arXiv 上标为 CC BY 4.0 的论文），放进 refs/<图型>/，
这些文件随仓库一起提交，出处和许可见 refs/README.md。

    python refs/fetch_refs.py            # 重新下载随仓库分发的图
    python refs/fetch_refs.py --local    # 另外把不能再分发的图下载到 refs/_local/，只供本机查看

refs/_local/ 已写进 .gitignore，不要提交。
"""
from __future__ import annotations

import argparse
import pathlib
import urllib.request

BASE = "https://arxiv.org/html/"
MAX_WIDTH = 2400          # 超过这个宽度的图等比缩小，避免仓库过大
CC_BY = "CC BY 4.0"
ARXIV = "arXiv non-exclusive"    # 只授权 arXiv 分发，第三方不能再分发

# (保存路径, arXiv 版本目录, 文件, 论文, 图号, 许可)
FIGURES = [
    ("teaser/acp_fig1_compliance-requirements.png", "2410.09309v2", "complance-teaser-v5.png", "Adaptive Compliance Policy", "Fig. 1", CC_BY),
    ("teaser/factr_fig1_teaser.jpg", "2502.17432v2", "images/main_teaser.jpg", "FACTR", "Fig. 1", CC_BY),
    ("teaser/3d-vitac_fig1_teaser.png", "2410.24091v2", "teaser_3.png", "3D-ViTac", "Fig. 1", CC_BY),
    ("pipeline/openvla_fig2_architecture.png", "2406.09246v3", "openvla_model.png", "OpenVLA", "Fig. 2", CC_BY),
    ("pipeline/octo_architecture.png", "2405.12213v2", "architecture.png", "Octo", "model architecture", CC_BY),
    ("pipeline/hil-serl_fig2_overview.png", "2410.21845v3", "fig2_1.png", "HIL-SERL", "Fig. 2", CC_BY),
    ("pipeline/3d-vitac_fig3_policy.png", "2410.24091v2", "method_v5.png", "3D-ViTac", "Fig. 3", CC_BY),
    ("filmstrip/acp_fig6_flipping-stiffness.png", "2410.09309v2", "Flipup_curves_v2.png", "Adaptive Compliance Policy", "Fig. 6", CC_BY),
    ("filmstrip/acp_fig8_wiping-comparison.png", "2410.09309v2", "wiping_motion.png", "Adaptive Compliance Policy", "Fig. 8", CC_BY),
    ("filmstrip/factr_attention-analysis.png", "2502.17432v2", "rollout_analysis.png", "FACTR", "attention analysis", CC_BY),
    ("filmstrip/3d-vitac_fig4_rollout.png", "2410.24091v2", "quantative_result_2.png", "3D-ViTac", "Fig. 4", CC_BY),
    ("results/openvla_fig3_bridge-results.png", "2406.09246v3", "bridge_results.png", "OpenVLA", "Fig. 3", CC_BY),
    # ---- 2026 Bento 全景 Overview 与英伟达 / 北美大组高密度系统总览（CC BY 4.0）----
    ("bento/aspire_fig1_overview.png", "2607.00272v2", "system_design.png", "ASPIRE", "Fig. 1", CC_BY),
    ("bento/trex_fig3_mot-overview.png", "2606.17055v2", "model_v2_0524.png", "T-Rex", "Fig. 3", CC_BY),
    ("bento/cosmos3_fig1_overview.png", "2606.02800v4", "tikz_cosmos3_overview.png", "Cosmos 3", "Fig. 1", CC_BY),
    ("bento/robottt_fig2_overview.png", "2607.15275v1", "model_arch-fig.png", "RoboTTT", "Fig. 2", CC_BY),
    ("bento/groot-n1_fig2_overview.png", "2503.14734v2", "groot_inference_yuke_v2.png", "GR00T N1", "Fig. 2", CC_BY),
    ("bento/groot-n1_fig3_architecture.png", "2503.14734v2", "groot_model_v6.png", "GR00T N1", "Fig. 3", CC_BY),
    # ---- 以下论文不能再分发：只在加 --local 时下载到 refs/_local/ ----
    ("_local/umi_fig1_teaser.png", "2402.10329v3", "UMI-Teaser.png", "UMI", "Fig. 1", ARXIV),
    ("_local/umi_fig5_policy-interface.png", "2402.10329v3", "UMI-method.png", "UMI", "Fig. 5", ARXIV),
    ("_local/umi_fig7_rollouts.png", "2402.10329v3", "UMI-Task.png", "UMI", "Fig. 7", ARXIV),
    ("_local/pi0_fig1_teaser.png", "2410.24164v4", "teaser_fig.png", "pi0", "Fig. 1", ARXIV),
    ("_local/pi0_fig3_overview.png", "2410.24164v4", "overview.png", "pi0", "Fig. 3", ARXIV),
    ("_local/pi0_finetune-bars.png", "2410.24164v4", "figures/complex_finetune.png", "pi0", "fine-tuning results", ARXIV),
    ("_local/robota-rsi_fig1_bento.png", "2612.13193v1", "fig-teaser.png", "Robota-RSI", "Fig. 1", ARXIV),
    ("_local/robota-rsi_fig2_lifecycle.png", "2612.13193v1", "fig-lifecycle.png", "Robota-RSI", "Fig. 2", ARXIV),
    ("_local/pyrua_fig1_hero-bento.png", "2612.17172v1", "fig_teaser.png", "PyRUA-Coder 1.0", "Fig. 1", ARXIV),
    ("_local/pyrua_fig2_method-bento.png", "2612.17172v1", "fig_method.png", "PyRUA-Coder 1.0", "Fig. 2", ARXIV),
]


def shrink(path: pathlib.Path) -> str:
    """宽度超过 MAX_WIDTH 时等比缩小。返回对文件做过的改动说明。"""
    try:
        from PIL import Image
    except ImportError:
        return "unchanged (Pillow not installed, not resized)"
    with Image.open(path) as im:
        w, h = im.size
        if w <= MAX_WIDTH:
            return f"unchanged, {w}x{h}"
        new = (MAX_WIDTH, round(h * MAX_WIDTH / w))
        im = im.resize(new, Image.LANCZOS)
        if path.suffix.lower() in (".jpg", ".jpeg"):
            im.convert("RGB").save(path, quality=90)
        else:
            im.save(path)
        return f"resized from {w}x{h} to {new[0]}x{new[1]}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--local", action="store_true", help="也下载不能再分发的图到 refs/_local/")
    ap.add_argument("--out", default=str(pathlib.Path(__file__).resolve().parent), help="输出目录")
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    for rel, version, name, paper, fig, lic in FIGURES:
        if lic != CC_BY and not args.local:
            continue
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        url = f"{BASE}{version}/{name}"
        req = urllib.request.Request(url, headers={"User-Agent": "robotics-paper-kit reference fetch"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            dst.write_bytes(resp.read())
        print(f"{rel:48s} {paper} {fig} [{lic}] {shrink(dst)}")


if __name__ == "__main__":
    main()
