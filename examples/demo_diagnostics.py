"""demo_diagnostics.py —— 跨指标胜负矩阵 + 失败模式分类（通栏，两个面板）

画法要点：
  (a) 胜负矩阵：行 = 方法，列 = 指标；三种符号同时变形状和颜色（实心圆 / 空心方 / 叉），
      判定阈值写在图里；本文那一行排在最上面并加粗
  (b) 失败模式：水平堆叠条，长度是失败试次数，不用饼图；段内写计数，行尾写失败数 / 总试次；
      类别用灰阶 + 纹理区分，最大的一类用最深的颜色

数据是手写的示例，不是实验结果。
运行：python examples/demo_diagnostics.py   →  examples/demo_diagnostics.pdf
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

S.use(columnwidth_pt=252.0, textwidth_pt=516.0)     # 换成目标模板的实测值
C, T = S.C, S.TEXT
fig, (axm, axf) = plt.subplots(1, 2, figsize=S.figsize("text", 2.05),
                               gridspec_kw=dict(width_ratios=[1.0, 1.15], wspace=0.12))

# ---- (a) 胜负矩阵 ----
methods = ["Ours", "Baseline A", "Baseline B", "Baseline C"]
metrics = ["Success ↑", "Force ↓", "Time ↓", "Smooth ↑", "Delay ↓"]
# 2 = 与最优相差 5% 以内，1 = 相差 20% 以内，0 = 更差
grade = np.array([[2, 2, 1, 2, 2],
                  [1, 0, 2, 1, 2],
                  [2, 0, 0, 1, 1],
                  [0, 1, 2, 0, 2]])
look = {2: dict(marker="o", s=34, facecolor=C["pos"], edgecolor=C["pos"], linewidth=0.8),
        1: dict(marker="s", s=24, facecolor="white", edgecolor=C["gray_dark"], linewidth=0.9),
        0: dict(marker="x", s=30, color=C["neg"], linewidth=1.3)}
for r in range(len(methods)):
    for c in range(len(metrics)):
        axm.scatter(c, r, zorder=3, **look[grade[r, c]])
axm.set_xticks(range(len(metrics)), metrics)
axm.set_yticks(range(len(methods)), methods)
axm.get_yticklabels()[0].set_fontweight("bold")
axm.xaxis.tick_top()
axm.tick_params(length=0, pad=3)
axm.set_xlim(-0.5, len(metrics) - 0.5)
axm.set_ylim(len(methods) - 0.45, -0.55)
axm.grid(False)
for sp in axm.spines.values():
    sp.set_visible(False)
axm.axhline(0.5, color=C["gray_light"], lw=0.6)                 # 把本文那一行与基线隔开
for k, label, x in [(2, "within 5% of best", 0.00), (1, "within 20%", 0.44), (0, "worse", 0.72)]:
    axm.scatter(x + 0.02, -0.13, transform=axm.transAxes, clip_on=False, zorder=3, **look[k])
    axm.text(x + 0.06, -0.13, label, transform=axm.transAxes, va="center", fontsize=S.FS["annot"])
n_top = int((grade[0] == 2).sum())
axm.set_title(f"Ours is near-best on {n_top} of {len(metrics)} metrics", pad=18)
S.panel_letter(axm, "a", dx=-58, dy=19)

# ---- (b) 失败模式 ----
modes = ["Slip", "Jam", "Misalign", "Timeout"]
counts = {"Baseline A": [7, 4, 2, 1], "Ours": [1, 1, 2, 1]}     # 每种方法 40 次真机试验
n_trials = 40
fills = [dict(color=C["gray_dark"]), dict(color=C["gray_mid"]),
         dict(color=C["gray_light"], hatch="////"), dict(color="white", hatch="....")]
for row, (name, vals) in enumerate(counts.items()):
    left = 0
    for v, mode, f in zip(vals, modes, fills):
        axf.barh(row, v, left=left, height=0.52, edgecolor=C["ink"], linewidth=0.6, zorder=2, **f)
        dark = f["color"] in (C["gray_dark"], C["gray_mid"])
        axf.text(left + v / 2, row, str(v), ha="center", va="center", fontsize=S.FS["annot"],
                 color="white" if dark else C["ink"], zorder=4,
                 bbox=None if dark else dict(facecolor="white", edgecolor="none", pad=0.8))
        left += v
    axf.text(left + 0.3, row, f"{left} of {n_trials}", ha="left", va="center",
             fontsize=S.FS["annot"], color=T["gray_mid"])
axf.set_yticks(range(len(counts)), list(counts))
axf.get_yticklabels()[1].set_fontweight("bold")
axf.set_ylim(1.5, -0.5)
axf.set_xlim(0, 16.5)
axf.set_xticks([0, 5, 10, 15])
# 最窄的一段只有 1 次试验，放不下直接标注，所以这里用图例：无框，放在数据区上方
handles = [plt.Rectangle((0, 0), 1, 1, ec=C["ink"], lw=0.6, fc=f["color"], hatch=f.get("hatch"))
           for f in fills]
axf.legend(handles, modes, ncols=4, loc="lower left", bbox_to_anchor=(-0.01, 1.0),
           handlelength=1.1, handleheight=0.9, columnspacing=1.1)
axf.set_xlabel("Failed real-robot trials")
axf.grid(axis="y", visible=False)
axf.grid(axis="x", visible=True)
axf.tick_params(axis="y", length=0)
axf.spines["left"].set_visible(False)
axf.set_title(f"Slips drop from {counts['Baseline A'][0]} to {counts['Ours'][0]} of {n_trials} trials", pad=20)
S.panel_letter(axf, "b", dx=-52, dy=19)

out = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out, strict=True)
print("saved", out)
