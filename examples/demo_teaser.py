"""demo_teaser.py —— 头图 / Teaser（通栏）：照片 → 机理线稿 → 反差曲线

画法要点：
  1. 三块的小标题连起来是一句话，读者只看标题行就知道论文在说什么
  2. 左：一张主照片，只圈一处关键区域
  3. 中：同一区域的线稿，物理量（接触力）只画在线稿上；用两条细线把它和照片里的圈连起来
  4. 右：一条反差曲线，带一个从数据里算出来的关键数字
  5. 全图两种身份色：对照 = 朱红，本文 = 深蓝；强调色只用于那一处圈注

照片位是灰色占位，线稿和曲线是虚构的通用例子。
运行：python examples/demo_teaser.py   →  examples/demo_teaser.pdf
"""
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
from matplotlib.transforms import Affine2D

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import style_setup as S   # noqa: E402
import schematic as D     # noqa: E402

S.use(columnwidth_pt=252.0, textwidth_pt=516.0)     # 换成目标模板的实测值
C, T = S.C, S.TEXT
W, H = S.figsize("text", 2.25)
fig = plt.figure(figsize=(W, H))
ax = D.canvas(fig)
y0, ph, yh = 0.10, 1.80, 2.07                       # 面板底边、面板高、标题行高度

# ---- 标题行：三段连成一句话 ----
head = dict(va="center", fontsize=S.FS["label"])
ax.text(0.06, yh, "A vision-only policy jams the peg", ha="left", color=C["ink"], **head)
ax.text(2.62, yh, "because contact force is unseen;", ha="left", color=T["gray_mid"], **head)
ax.text(4.72, yh, "force feedback seats it at 4 N", ha="left", color=T["ours"], fontweight="bold", **head)

# ---- 左：主照片，只圈一处 ----
D.image_slot(ax, 0.06, y0, 2.25, ph, caption="Real robot · peg insertion", tag="Real")
spot = D.callout(ax, 1.20, 0.62, 0.62, 0.62)

# ---- 中：线稿面板（照片里那一处的放大），物理量只画在这里 ----
sx, sw = 2.62, 1.90
ax.add_patch(Rectangle((sx, y0), sw, ph, fc="#FFFFFF", ec=C["accent"], lw=1.0, zorder=1))
for (xa, ya), (xb, yb) in [((1.82, 1.24), (sx, y0 + ph)), ((1.82, 0.62), (sx, y0))]:
    ax.plot([xa, xb], [ya, yb], color=C["accent"], lw=0.8, zorder=1)   # 放大引线

top, hole_l, hole_r = 1.00, 3.40, 3.78               # 夹具上表面高度、孔的左右壁
for bx, bw in [(2.74, hole_l - 2.74), (hole_r, 4.40 - hole_r)]:
    ax.add_patch(Rectangle((bx, 0.26), bw, top - 0.26, fc="#DADADA", ec=C["ink"], lw=0.8, zorder=3))
ax.add_patch(Rectangle((hole_l + 0.04, 0.30), 0.30, 1.30, fc="none", ec=C["gray_mid"], lw=0.7,
                       ls=(0, (3, 2)), zorder=3))                      # 目标位姿（虚线）
tilt = Affine2D().rotate_deg_around(3.56, 0.66, -11) + ax.transData     # 卡住的销：倾斜 11°
ax.add_patch(Rectangle((3.41, 0.66), 0.30, 1.05, fc="#FFFFFF", ec=C["ink"], lw=1.0, transform=tilt, zorder=4))
for gx in (3.30, 3.71):                                                # 两根手指
    ax.add_patch(Rectangle((gx, 1.38), 0.11, 0.40, fc=C["gray_mid"], ec=C["ink"], lw=0.8,
                           transform=tilt, zorder=5))
for (cx, cy), dx in [((hole_r, top), 0.34), ((hole_l, 0.70), -0.34)]:  # 两个接触点和接触力
    ax.plot(cx, cy, "o", ms=3.5, color=C["base"], zorder=7)
    D.arrow(ax, (cx + dx, cy), (cx + np.sign(dx) * 0.03, cy), color=C["base"], lw=1.3, head=7, zorder=6)
ax.text(4.44, 1.13, "contact\nforce", ha="right", va="bottom", fontsize=S.FS["annot"], color=T["base"],
        linespacing=1.1, zorder=7)
ax.text(2.72, 1.80, "peg", ha="left", va="top", fontsize=S.FS["annot"], zorder=7)
ax.text(2.80, 0.42, "fixture", ha="left", va="center", fontsize=S.FS["annot"], zorder=7)
ax.text(hole_l + 0.19, 0.17, "goal pose", ha="center", va="center", fontsize=S.FS["annot"],
        color=T["gray_mid"], zorder=7)
ax.annotate("", xy=(3.50, 1.52), xytext=(2.98, 1.72), zorder=7,
            arrowprops=dict(arrowstyle="-", lw=0.6, color=C["gray_dark"]))

# ---- 右：反差曲线 + 一个关键数字 ----
axp = D.plot_axes(fig, 5.18, 0.42, 1.88, 1.40)
rng = np.random.default_rng(3)
t = np.linspace(0, 3.5, 300)
ours = 4.0 / (1 + np.exp(-(t - 1.6) * 9)) + rng.normal(0, 0.06, t.size)
base = (9.2 * np.exp(-((t - 2.05) / 0.42) ** 2) + 4.2 / (1 + np.exp(-(t - 1.6) * 9))) * (t > 1.2) \
    + rng.normal(0, 0.06, t.size)
axp.axhline(4.0, color=C["gray_mid"], lw=0.8, ls=(0, (4, 2)))
axp.plot(t, base, color=C["base"], lw=1.0, ls=(0, (4, 2)))
axp.plot(t, ours, color=C["ours"], lw=1.3)
peak = base.max()
axp.text(t[base.argmax()] - 0.12, peak, f"{peak:.0f} N", ha="right", va="center",
         fontsize=S.FS["annot"], color=T["base"])
axp.text(0.9, 6.3, "Vision only", ha="center", va="center", fontsize=S.FS["annot"], color=T["base"])
axp.text(3.45, 2.6, "Ours", ha="right", va="center", fontsize=S.FS["annot"], color=T["ours"])
axp.text(0.05, 4.35, "target", ha="left", va="bottom", fontsize=S.FS["annot"], color=T["gray_mid"])
axp.set_xlim(0, 3.5)
axp.set_ylim(-0.5, 15)
axp.set_yticks([0, 4, 8, 12])
axp.set_xlabel("Time (s)")
axp.set_ylabel("Normal force (N)")

out = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out, strict=True, min_pt=6.0)            # 角标允许 6.5 pt
print("saved", out)
