"""demo_bento_triad.py —— 2026 Bento 全景 Overview 骨架 A：01 / 02 / 03 三栏全包仪表盘（通栏）

对标论文风格：Cosmos-Latent-Policy (NVIDIA, 2026)、T-Rex (UC Berkeley + NVIDIA + Stanford, 2026)

画法要点：
  1. 三张浅灰圆角 Bento 卡片横向并排，用 01 / 02 / 03 主色编号徽章锁死阅读顺序：数据 → 核心网关 → 结果与开源
  2. 全图只有中栏本文核心模块和右栏本文结果柱用高饱和主色，其余冻结模块与对照均用灰阶降噪
  3. 右栏内嵌 D.plot_axes 真坐标轴微柱图（不手画假柱子），下方配真机缩略图与交付物胶囊
  4. 英寸画布 1:1 出图，通过 strict=True 体检

内容是虚构的通用例子，不对应任何一篇论文。
运行：python examples/demo_bento_triad.py   →  examples/demo_bento_triad.pdf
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
fig = plt.figure(figsize=S.figsize("text", 2.55))
ax = D.canvas(fig)

# ---- 01 左栏：多源数据规模与 KPI ----
D.bento_card(ax, 0.05, 0.06, 1.96, 2.43, title="Training Data", step="01")
D.image_slot(ax, 0.13, 1.54, 0.87, 0.64, tag="Ego video", placeholder="")
D.image_slot(ax, 1.06, 1.54, 0.87, 0.64, tag="Sim rollout", placeholder="")
D.image_slot(ax, 0.13, 0.82, 0.87, 0.64, tag="Teleop", placeholder="")
D.image_slot(ax, 1.06, 0.82, 0.87, 0.64, tag="Tactile", placeholder="")

D.pill_tag(ax, 0.13, 0.56, "1,200 h video", role="soft", w=0.87, h=0.18, fontsize=6.5)
D.pill_tag(ax, 1.06, 0.56, "85k demos", role="muted", w=0.87, h=0.18, fontsize=6.5, weight="regular")
D.pill_tag(ax, 0.13, 0.27, "180 objects", role="muted", w=0.87, h=0.18, fontsize=6.5, weight="regular")
D.pill_tag(ax, 1.06, 0.27, "6 robots", role="muted", w=0.87, h=0.18, fontsize=6.5, weight="regular")

# ---- 02 中栏：冻结主干 → 本文核心网关 → 闭环动作头 ----
D.bento_card(ax, 2.11, 0.06, 2.84, 2.43, title="Latent Action Gateway", step="02", tint="white")
img = D.image_slot(ax, 2.21, 1.66, 0.72, 0.50, tag="RGB", placeholder="")
vlm = D.box(ax, 3.16, 1.66, 1.66, 0.50, "Frozen VLM backbone\n(pre-trained · 5 Hz)", role="ghost")
D.arrow(ax, img["r"], vlm["l"])

# 本文唯一高饱和模块
gw = D.box(ax, 2.66, 0.98, 2.02, 0.36, "Learnable Latent Gateway", role="new", weight="bold")
D.arrow(ax, (3.99, 1.66), (3.99, 1.34), color=C["ours"])
D.pills(ax, 3.30, 1.50, n=4, color=C["ours"], w=0.10, h=0.06, gap=0.03)
ax.text(3.22, 1.50, "queries", ha="right", va="center", fontsize=6.5, color=T["ours"])
D.pill_tag(ax, 2.21, 0.80, "no video gen", role="muted", w=0.76, h=0.16, fontsize=6.0, weight="regular")

st = D.box(ax, 2.21, 0.22, 0.78, 0.44, "Robot\nstate", role="data")
act = D.box(ax, 3.22, 0.22, 1.60, 0.44, "Reactive Action Expert\n(flow head · 50 Hz)", role="plain")
D.arrow(ax, st["r"], act["l"])
D.arrow(ax, (3.99, 0.98), (3.99, 0.66), color=C["ours"])
D.route(ax, [(4.82, 0.44), (4.88, 0.44), (4.88, 1.16), (4.68, 1.16)], color=C["ours"], lw=0.8)

# ---- 03 右栏：内嵌真坐标轴微柱图 + 真机缩略 + 开源交付 ----
D.bento_card(ax, 5.05, 0.06, 2.04, 2.43, title="Results & Release", step="03")
axm = D.plot_axes(fig, 5.20, 1.26, 1.76, 0.86)
axm.set_facecolor(D.TINT["card"])
labels = ["Base", "SFT", "Ours"]
vals = [51, 68, 84]
cols = [C["gray_light"], C["gray_mid"], C["ours"]]
bars = axm.bar(np.arange(3), vals, width=0.56, color=cols, edgecolor=C["ink"], linewidth=0.5, zorder=3)
for i, v in enumerate(vals):
    axm.text(i, v + 4, f"{v}%", ha="center", va="bottom", fontsize=6.5,
             fontweight="bold" if i == 2 else "regular",
             color=T["ours"] if i == 2 else C["ink"])
axm.set_ylim(0, 114)
axm.set_xticks(np.arange(3))
axm.set_xticklabels(labels, fontsize=6.5)
axm.set_yticks([])
axm.spines["left"].set_visible(False)
axm.grid(False)
axm.tick_params(axis="x", length=0, pad=2)
axm.set_title("Real-robot SR (%) ↑", fontsize=6.5, pad=2, color=C["gray_dark"])

D.image_slot(ax, 5.14, 0.48, 0.88, 0.54, tag="Single-arm", placeholder="")
D.image_slot(ax, 6.10, 0.48, 0.88, 0.54, tag="Bimanual", placeholder="")
D.pill_tag(ax, 5.14, 0.24, "Weights", role="code", w=0.58, h=0.16, fontsize=6.5, weight="regular")
D.pill_tag(ax, 5.78, 0.24, "Sim", role="code", w=0.40, h=0.16, fontsize=6.5, weight="regular")
D.pill_tag(ax, 6.24, 0.24, "Robot API", role="code", w=0.74, h=0.16, fontsize=6.5, weight="regular")

out_pdf = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out_pdf, strict=True, min_pt=6.0)
fig.savefig(out_pdf.with_suffix(".png"), dpi=200)
print("saved", out_pdf)
