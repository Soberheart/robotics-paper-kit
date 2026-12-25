"""demo_bento_dock.py —— 2026 Bento 全景 Overview 骨架 B：顶栏全本体 Dock + 中央核心卡 + 底栏证据微卡（通栏）

对标论文风格：Robota-RSI (NVIDIA, 2026)、Narcissus (NVIDIA, 2026)、ASPIRE (NVIDIA + CMU + Berkeley, 2026)

画法要点：
  1. 顶栏等宽 6 帧多本体缩略图 Dock，一行交代泛化广度
  2. 中段用燕尾进度条（Pre-train > Consolidate > Post-train）与代码药丸直呈核心机制，反馈回路走虚线
  3. 底栏 3 张带主色左竖杠的 Bento 证据微卡，第 3 张内嵌 D.plot_axes 真实微柱图 + 倍率胶囊
  4. 英寸画布 1:1 出图，通过 strict=True 体检

内容是虚构的通用例子，不对应任何一篇论文。
运行：python examples/demo_bento_dock.py   →  examples/demo_bento_dock.pdf
"""
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import style_setup as S   # noqa: E402
import schematic as D     # noqa: E402

S.use(columnwidth_pt=252.0, textwidth_pt=516.0)     # 换成目标模板的实测值
C, T = S.C, S.TEXT
fig = plt.figure(figsize=S.figsize("text", 2.82))
ax = D.canvas(fig)

# ---- 顶栏：多本体 / 多平台 Dock ----
D.dock_strip(ax, 0.05, 2.14, 7.04, 0.62,
             tags=["Sim-A", "Sim-B", "UR5e", "Franka", "Bimanual", "Humanoid"],
             title="One shared harness across tasks, platforms, and embodiments",
             note="2 sims · 4 real robots")

# ---- 中段：输入卡 → 中央高亮核心卡 → 执行与闭环校验 ----
D.bento_card(ax, 0.05, 1.04, 1.72, 1.00, title="Inputs", tint="white")
ax.text(0.13, 1.74, "“assemble gear & seat”", ha="left", va="center",
        fontsize=6.5, color=C["gray_dark"], style="italic")
D.image_slot(ax, 0.13, 1.12, 0.74, 0.48, tag="Head", placeholder="")
D.image_slot(ax, 0.94, 1.12, 0.74, 0.48, tag="Wrist", placeholder="")

D.bento_card(ax, 1.98, 1.04, 3.16, 1.00, tint="ours", ec=C["ours"], lw=0.9)
ax.text(3.56, 1.90, "Unified Skill Harness", ha="center", va="center",
        fontsize=8.0, fontweight="bold", color=C["ink"])
D.stage_chevrons(ax, 2.12, 1.48, 2.88, 0.25, ["Pre-train", "Consolidate", "Post-train"], active=1)
D.pill_tag(ax, 2.12, 1.22, "pick_gear()", role="code", w=0.92, h=0.17, fontsize=6.2, weight="regular")
D.pill_tag(ax, 3.10, 1.22, "align_peg()", role="code", w=0.94, h=0.17, fontsize=6.2, weight="regular")
D.pill_tag(ax, 4.10, 1.22, "seat(4N)", role="code", w=0.90, h=0.17, fontsize=6.2, weight="regular")

D.bento_card(ax, 5.35, 1.04, 1.74, 1.00, title="Skill Execution", tint="white")
t = np.linspace(0, 1, 80)
ax.plot(5.47 + 1.50 * t, 1.58 + 0.12 * np.sin(2.5 * np.pi * t), color=C["ours"], lw=1.1, zorder=4)
ax.axhline(1.58, xmin=5.47 / 7.14, xmax=6.97 / 7.14, color=C["grid"], lw=0.6, zorder=2)
D.pill_tag(ax, 5.47, 1.22, "ok · left arm · 0.4 mm", role="soft", w=1.50, h=0.17, fontsize=6.2, weight="regular")

D.arrow(ax, (1.77, 1.54), (1.98, 1.54), color=C["gray_dark"])
D.arrow(ax, (5.14, 1.66), (5.35, 1.66), color=C["gray_dark"])
D.arrow(ax, (5.35, 1.32), (5.14, 1.32), color=C["ours"], ls=(0, (3, 2)), lw=1.0)

# ---- 底栏：三张带主色左竖杠的 Bento 证据微卡 ----
D.bento_card(ax, 0.05, 0.06, 2.28, 0.88, title="Pre-training", accent_bar=True)
D.image_slot(ax, 0.13, 0.30, 1.02, 0.38, tag="Task A", placeholder="")
D.image_slot(ax, 1.22, 0.30, 1.02, 0.38, tag="Task B", placeholder="")
ax.text(0.13, 0.16, "9.1% → 38.5% →", ha="left", va="center", fontsize=6.5, color=C["gray_dark"])
ax.text(0.99, 0.16, "49.4% (+10.9 pts)", ha="left", va="center", fontsize=6.5, fontweight="bold", color=T["ours"])

D.bento_card(ax, 2.43, 0.06, 2.28, 0.88, title="Zero-shot Transfer", accent_bar=True)
D.image_slot(ax, 2.51, 0.30, 1.02, 0.38, tag="Sim", placeholder="")
D.image_slot(ax, 3.60, 0.30, 1.02, 0.38, tag="Real", placeholder="")
ax.text(2.51, 0.16, "Unseen robot:", ha="left", va="center", fontsize=6.5, color=C["gray_dark"])
ax.text(3.22, 0.16, "+22.3 pts", ha="left", va="center", fontsize=6.5, fontweight="bold", color=T["ours"])

D.bento_card(ax, 4.81, 0.06, 2.28, 0.88, title="Post-training", accent_bar=True, note="1.5× faster")
axp = D.plot_axes(fig, 4.96, 0.24, 1.98, 0.44)
axp.set_facecolor(D.TINT["card"])
vals = [0.29, 0.39, 0.49]
cols = [C["gray_light"], C["gray_mid"], C["ours"]]
axp.bar(np.arange(3), vals, width=0.54, color=cols, edgecolor=C["ink"], linewidth=0.5, zorder=3)
for i, v in enumerate(vals):
    axp.text(i, v + 0.03, f"{v:.2f}", ha="center", va="bottom", fontsize=6.2,
             fontweight="bold" if i == 2 else "regular",
             color=T["ours"] if i == 2 else C["ink"])
axp.set_ylim(0, 0.68)
axp.set_xticks(np.arange(3))
axp.set_xticklabels(["Scratch", "Pretrain", "Ours"], fontsize=6.2)
axp.set_yticks([])
axp.spines["left"].set_visible(False)
axp.grid(False)
axp.tick_params(axis="x", length=0, pad=1.5)

out_pdf = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out_pdf, strict=True, min_pt=6.0)
fig.savefig(out_pdf.with_suffix(".png"), dpi=200)
print("saved", out_pdf)
