"""demo_filmstrip.py —— 真机 / 仿真关键帧条带，下挂同一时间轴的力曲线（通栏）

画法要点：
  1. 行 = 方法，列 = 时刻；两行取同一组时刻，帧等宽等高
  2. 曲线的时间轴与帧对齐：每一帧正好悬在它那个时刻的正上方，用细竖线钉住
  3. 关键事件（接触）那一列用强调色边框，曲线上同一时刻用同色竖带
  4. 每帧底部一条说明、右上角时间戳、首帧左上角标 Real / Sim
  5. 失败只写一个短语，写在失败那一帧上

图像位是灰色占位，用 image=数组 换成真机照片；曲线数据是随机种子生成的示例。
运行：python examples/demo_filmstrip.py   →  examples/demo_filmstrip.pdf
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
W, H = S.figsize("text", 3.05)
fig = plt.figure(figsize=(W, H))
ax = D.canvas(fig)

times = [0.0, 0.8, 1.6, 2.4, 3.2]                    # 五帧对应的时刻（s）
key = 2                                              # 关键帧：接触发生的那一帧
x0, gap = 0.70, 0.05
fw = (W - x0 - 0.06 - gap * (len(times) - 1)) / len(times)
fh = 0.80
rows = [
    ("Ours", T["ours"], 2.17, ["approach", "align", "contact", "insert", "seated"]),
    ("Baseline", T["base"], 1.30, ["approach", "align", "contact", "jams", "slips out"]),
]
centers = [x0 + fw / 2 + i * (fw + gap) for i in range(len(times))]

for name, color, y, steps in rows:
    ax.text(x0 - 0.08, y + fh / 2, name, ha="right", va="center", fontsize=S.FS["label"],
            fontweight="bold" if name == "Ours" else "regular", color=color)
    for i, (t, step) in enumerate(zip(times, steps)):
        failed = name == "Baseline" and i >= 3
        D.image_slot(ax, x0 + i * (fw + gap), y, fw, fh, caption=step, time=f"{t:.1f} s",
                     tag="Real" if i == 0 else None, placeholder="frame",
                     border=C["accent"] if i == key else (C["base"] if failed else None))

# ---- 力曲线：x 轴按"每英寸多少秒"换算，让每个时刻落在对应帧的正下方 ----
sec_per_in = (times[-1] - times[0]) / (centers[-1] - centers[0])
px0, pw = x0, W - x0 - 0.06
axp = D.plot_axes(fig, px0, 0.40, pw, 0.72)
axp.set_xlim(times[0] - (centers[0] - px0) * sec_per_in,
             times[-1] + (px0 + pw - centers[-1]) * sec_per_in)

rng = np.random.default_rng(3)
t = np.linspace(-0.2, 3.5, 400)
ours = 4.0 / (1 + np.exp(-(t - 1.6) * 9)) + rng.normal(0, 0.06, t.size)
base = np.where(t < 2.75, 9.2 * np.exp(-((t - 2.05) / 0.42) ** 2) + 4.2 / (1 + np.exp(-(t - 1.6) * 9)),
                0.0) * (t > 1.2) + rng.normal(0, 0.06, t.size)
axp.axvspan(times[key] - 0.05, times[key] + 0.05, color=C["accent"], alpha=0.35, lw=0)
axp.axhline(4.0, color=C["gray_mid"], lw=0.8, ls=(0, (4, 2)))
axp.plot(t, base, color=C["base"], lw=1.0, ls=(0, (4, 2)))
axp.plot(t, ours, color=C["ours"], lw=1.3)
axp.text(3.56, 4.25, "target 4 N", ha="right", va="bottom", fontsize=S.FS["annot"], color=T["gray_mid"])
# 图上的数字从数据里算，不手写：标注、标题、正文才不会对不上
axp.text(2.62, 11.6, f"Baseline peaks at {base.max():.0f} N, then slips", ha="left", va="center",
         fontsize=S.FS["annot"], color=T["base"])
axp.text(3.56, 2.0, "Ours holds 4 N", ha="right", va="center", fontsize=S.FS["annot"], color=T["ours"])
axp.set_ylim(-0.8, 15.0)
axp.set_yticks([0, 4, 8, 12])
axp.set_xticks(times)
axp.grid(axis="x", visible=True)                    # 竖网格正好落在各帧的时刻上
axp.set_xlabel("Time (s)")
axp.set_ylabel("Normal force (N)")

# ---- 把每一帧钉在曲线的对应时刻上 ----
for i, cx in enumerate(centers):
    ax.plot([cx, cx], [1.12, 1.30], color=C["accent"] if i == key else C["gray_light"],
            lw=1.5 if i == key else 0.6, zorder=1)

out = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out, strict=True, min_pt=6.0)            # 时间戳和角标允许 6.5 pt
print("saved", out)
