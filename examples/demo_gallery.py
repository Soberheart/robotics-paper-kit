"""demo_gallery.py —— 四种统计图型的最小示例（哑铃 / 阶梯柱 + 个体点 / 响应曲线 / 帕累托散点）

数据全部由固定随机种子生成，只用来演示样式，不是任何实验结果。
运行：python examples/demo_gallery.py   →  examples/demo_gallery.pdf
"""
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]         # style_setup.py 放在同级或上一级目录都能找到
import style_setup as S   # noqa: E402

S.use(columnwidth_pt=252.0, textwidth_pt=516.0)     # 换成目标模板的实测值
rng = np.random.default_rng(7)
C, T = S.C, S.TEXT

fig, axs = plt.subplots(1, 4, figsize=S.figsize("text", 2.25),
                        gridspec_kw=dict(width_ratios=[1.15, 1.0, 1.1, 1.05]))

# ---- (a) 配对差距哑铃图：同一任务两种条件，按差值排序，行尾写 Δ ----
ax = axs[0]
tasks = ["Peg insert", "Wipe", "Door open", "Cable route", "Pour", "Stack"]
base = np.array([4.8, 3.9, 3.1, 5.6, 2.4, 2.0])
ours = base - np.array([2.9, 1.7, 0.9, 3.8, 0.5, 0.3])
order = np.argsort(base - ours)                      # 差值最大的排在最上面
y = np.arange(len(tasks))
ax.hlines(y, ours[order], base[order], color=C["gray_mid"], lw=1.2, zorder=1)
ax.scatter(base[order], y, s=20, marker="s", facecolor="white", edgecolor=C["base"], linewidth=0.9, zorder=2)
ax.scatter(ours[order], y, s=20, marker="o", color=C["ours"], zorder=2)
for yi, i in zip(y, order):
    ax.text(base[i] + 0.25, yi, f"−{base[i] - ours[i]:.1f}", va="center", fontsize=S.FS["annot"])
top = order[-1]
ax.annotate("Ours", (ours[top], y[-1]), xytext=(0, 6), textcoords="offset points",
            ha="center", color=T["ours"], fontsize=S.FS["annot"])
ax.annotate("Baseline", (base[top], y[-1]), xytext=(0, 6), textcoords="offset points",
            ha="center", color=T["base"], fontsize=S.FS["annot"])
ax.set_yticks(y, [tasks[i] for i in order])
ax.set_xlim(0, 6.9)
ax.set_ylim(-0.6, len(tasks) - 0.2)
ax.set_xlabel("Position error (mm) ↓")
ax.grid(axis="y", visible=False)
ax.grid(axis="x", visible=True)
ax.tick_params(axis="y", length=0)
ax.spines["left"].set_visible(False)
ax.set_title(f"Error drops on all {len(tasks)} tasks")
S.panel_letter(ax, "a", dx=-46)

# ---- (b) 阶梯柱 + 个体种子点：有序等级，柱从 0 起，标出首尾倍数 ----
ax = axs[1]
levels = ["0.05", "0.2", "0.5", "1.0"]
means = np.array([0.42, 0.55, 0.98, 1.61])
seeds = means[:, None] + rng.normal(0, 0.07, size=(4, 5))        # 每级 5 个种子
m = seeds.mean(axis=1)
x = np.arange(4)
ax.bar(x, m, width=0.62, color=[C["ours"]] + [C["gray_light"]] * 3, edgecolor=C["ink"], linewidth=0.6, zorder=2)
jit = np.linspace(-0.18, 0.18, 5)                                  # 均匀错开，不用随机抖动
for xi in x:
    ax.scatter(xi + jit, seeds[xi], s=7, color=C["ink"], alpha=0.75, linewidth=0, zorder=3)
ax.annotate("", xy=(3, m[3] + 0.16), xytext=(0, m[3] + 0.16),
            arrowprops=dict(arrowstyle="<->", lw=0.6, color=C["gray_dark"], shrinkA=0, shrinkB=0))
ax.text(1.5, m[3] + 0.20, f"×{m[3] / m[0]:.1f}", ha="center", va="bottom", fontsize=S.FS["annot"])
ax.set_xticks(x, levels)
ax.set_ylim(0, 2.3)
ax.set_xlabel("Force resolution (N)")
ax.set_ylabel("Tracking error (N)")
S.better(ax, "lower", "upper left")
ax.set_title("Coarser sensing hurts")
S.panel_letter(ax, "b")

# ---- (c) 响应曲线：均值线 + 种子范围带，线尾直接标名，拐点用虚线标出 ----
ax = axs[2]
load = np.linspace(0, 2.0, 9)
for i, (name, key, knee) in enumerate([("Ours", "ours", 1.5), ("Baseline", "base", 0.9)]):
    runs = 100 / (1 + np.exp((load - knee) * 5.5)) + rng.normal(0, 3.0, size=(5, load.size))
    runs = np.clip(runs, 0, 100)
    mu = runs.mean(axis=0)
    ax.fill_between(load, runs.min(axis=0), runs.max(axis=0), color=C[key], alpha=0.18, linewidth=0)
    line, = ax.plot(load, mu, **S.style(i), clip_on=False, zorder=3)
    lx, ly, ha = (1.62, 72, "left") if key == "ours" else (0.74, 38, "right")
    ax.text(lx, ly, name, color=T[key], fontsize=S.FS["annot"], ha=ha, va="center")
ax.axvline(0.9, color=C["gray_mid"], lw=0.8, ls=(0, (4, 2)), zorder=1)
ax.text(0.86, 4, "0.9 kg", fontsize=S.FS["annot"], color=T["gray_mid"], ha="right", va="bottom")
ax.set_xlim(0, 2.0)
ax.set_ylim(0, 105)
ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
ax.set_xlabel("Payload (kg)")
ax.set_ylabel("Success (%)")
ax.set_title("Baseline fails 0.6 kg earlier")
S.panel_letter(ax, "c")

# ---- (d) 帕累托散点：其余方法灰色，本文上色，前沿用阶梯线 ----
ax = axs[3]
lat = np.array([18, 25, 34, 41, 55, 62, 80, 96])
suc = np.array([41, 58, 52, 71, 66, 79, 74, 83])
ours_pt = (30, 78)
ax.scatter(lat, suc, s=16, marker="s", facecolor="white", edgecolor=C["gray_mid"], linewidth=0.9, zorder=2)
pts = sorted(list(zip(lat, suc)) + [ours_pt])
front, best = [], -1
for l, s_ in pts:                                                  # 延迟升序，成功率刷新才进前沿
    if s_ > best:
        front.append((l, s_))
        best = s_
fx, fy = zip(*front)
ax.step(fx, fy, where="post", color=C["gray_dark"], lw=0.8, ls=(0, (4, 2)), zorder=1)
ax.scatter(*ours_pt, s=30, marker="o", color=C["ours"], zorder=3)
ax.annotate("Ours", ours_pt, xytext=(4, 5), textcoords="offset points", ha="left",
            color=T["ours"], fontsize=S.FS["annot"])
ax.text(97, 87.5, "Pareto front", ha="right", fontsize=S.FS["annot"], color=T["gray_mid"])
ax.set_xlim(10, 102)
ax.set_ylim(35, 92)
ax.set_xlabel("Latency (ms) ↓")
ax.set_ylabel("Success (%)")
ax.grid(axis="x", visible=True)
ax.annotate("better", xy=(0.62, 0.30), xytext=(0.80, 0.10), xycoords="axes fraction",
            ha="center", va="center", fontsize=S.FS["annot"], color=T["gray_mid"],
            arrowprops=dict(arrowstyle="->", lw=0.6, color=C["gray_dark"]))
ax.set_title("On the front at 30 ms")
S.panel_letter(ax, "d")

out = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out, strict=True)
print("saved", out)
