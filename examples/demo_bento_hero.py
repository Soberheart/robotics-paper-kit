"""demo_bento_hero.py —— 2026 Bento 全景 Overview 骨架 C：中央真机主场 + 左右四联量化微柱 + 底部任务带（通栏）

对标论文风格：PyRUA-Coder 1.0 (PKU + NVIDIA, 2026)

画法要点：
  1. 中央放一张洁净真机工作台主场照 + 方法名 + 双胶囊核心卖点（Real-Time / Zero-Shot）
  2. 左翼两联水平微柱（Token 消耗、延迟），灰蓝对比并在行尾直标倍率（26× fewer、16× faster）
  3. 右翼两联垂直微柱（域内与零样本成功率），带参照虚线与柱顶精确数字
  4. 底栏 6 帧零样本真机任务条带，一眼打通“效率 + 精度 + 真机部署”
  5. 英寸画布 1:1 出图，通过 strict=True 体检

内容是虚构的通用例子，不对应任何一篇论文。
运行：python examples/demo_bento_hero.py   →  examples/demo_bento_hero.pdf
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
fig = plt.figure(figsize=S.figsize("text", 2.76))
ax = D.canvas(fig)

# ---- 中央主场：洁净真机照片 + 方法标题 + 双胶囊标签 ----
D.image_slot(ax, 2.38, 1.38, 2.38, 1.30, caption="Unseen dual-arm workspace", tag="Real", placeholder="hero photo")
ax.text(3.57, 1.19, "Real-Time Policy 1.0", ha="center", va="center",
        fontsize=9.5, fontweight="bold", color=C["ink"])
D.pill_tag(ax, 2.66, 0.94, "Real-Time", role="ours", w=0.86, h=0.18, fontsize=7.0)
D.pill_tag(ax, 3.62, 0.94, "Zero-Shot", role="ink", w=0.86, h=0.18, fontsize=7.0)

# ---- 左翼：(a) Token 消耗微横柱 & (b) 延迟微横柱 ----
def _micro_hbar(x, y, w, h, title, ylabs, vals, vtxt, gain):
    axh = D.plot_axes(fig, x, y, w, h)
    yy = np.arange(2)
    cols = [C["gray_light"], C["ours"]]
    axh.barh(yy, vals, height=0.52, color=cols, edgecolor=C["ink"], linewidth=0.5, zorder=3)
    axh.invert_yaxis()
    vmax = max(vals)
    axh.text(vals[0] + vmax * 0.04, 0, vtxt[0], ha="left", va="center", fontsize=6.5, color=C["gray_dark"])
    axh.text(vals[1] + vmax * 0.04, 1, f"{vtxt[1]}  ({gain})", ha="left", va="center",
             fontsize=6.5, fontweight="bold", color=T["ours"])
    axh.set_xlim(0, vmax * 1.55)
    axh.set_yticks(yy)
    axh.set_yticklabels(ylabs, fontsize=6.5)
    axh.set_xticks([])
    axh.spines["bottom"].set_visible(False)
    axh.grid(False)
    axh.tick_params(axis="y", length=0, pad=3)
    axh.set_title(title, fontsize=7.0, fontweight="bold", pad=3)


_micro_hbar(0.46, 1.94, 1.76, 0.56, "a  Tokens / episode ↓", ["Base", "Ours"], [48.0, 1.8], ["48k", "1.8k"], "26× fewer")
_micro_hbar(0.46, 1.00, 1.76, 0.56, "b  Turn latency (s) ↓", ["Base", "Ours"], [12.8, 0.8], ["12.8s", "0.8s"], "16× faster")

# ---- 右翼：(c) 域内成功率微竖柱 & (d) 零样本成功率微竖柱 ----
axc = D.plot_axes(fig, 5.02, 1.94, 2.02, 0.56)
x = np.arange(3)
b_vals = [75, 62, 26]
o_vals = [88, 81, 44]
axc.bar(x - 0.17, b_vals, width=0.32, color=C["gray_light"], edgecolor=C["ink"], lw=0.5, zorder=3)
axc.bar(x + 0.17, o_vals, width=0.32, color=C["ours"], edgecolor=C["ink"], lw=0.5, zorder=3)
axc.axhline(75, color=C["gray_mid"], lw=0.7, ls=(0, (3, 2)), zorder=2)
for i in range(3):
    axc.text(i + 0.17, o_vals[i] + 4, f"{o_vals[i]}", ha="center", va="bottom",
             fontsize=6.2, fontweight="bold", color=T["ours"])
axc.set_ylim(0, 114)
axc.set_xticks(x)
axc.set_xticklabels(["Suite 1", "Suite 2", "Suite 3"], fontsize=6.5)
axc.set_yticks([])
axc.spines["left"].set_visible(False)
axc.grid(False)
axc.tick_params(axis="x", length=0, pad=2)
axc.set_title("c  In-domain success (%) ↑", fontsize=7.0, fontweight="bold", pad=3)

axd = D.plot_axes(fig, 5.02, 1.00, 2.02, 0.56)
d_vals = [23, 49, 61]
d_cols = [C["gray_light"], C["gray_mid"], C["ours"]]
axd.bar(np.arange(3), d_vals, width=0.52, color=d_cols, edgecolor=C["ink"], lw=0.5, zorder=3)
for i, v in enumerate(d_vals):
    axd.text(i, v + 3.5, f"{v}%", ha="center", va="bottom", fontsize=6.5,
             fontweight="bold" if i == 2 else "regular", color=T["ours"] if i == 2 else C["ink"])
axd.set_ylim(0, 86)
axd.set_xticks(np.arange(3))
axd.set_xticklabels(["Base", "SFT", "Ours"], fontsize=6.5)
axd.set_yticks([])
axd.spines["left"].set_visible(False)
axd.grid(False)
axd.tick_params(axis="x", length=0, pad=2)
axd.set_title("d  Unseen real-robot (%) ↑", fontsize=7.0, fontweight="bold", pad=3)

# ---- 底栏：(e) 6 帧零样本真机任务条带 ----
D.dock_strip(ax, 0.05, 0.06, 7.04, 0.66,
             tags=["Sort", "Wipe", "Pour", "Insert", "Fold", "Pack"],
             title="e  Zero-shot deployment on unseen real hardware",
             note="6 tasks · 20 trials each")

out_pdf = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out_pdf, strict=True, min_pt=6.0)
fig.savefig(out_pdf.with_suffix(".png"), dpi=200)
print("saved", out_pdf)
