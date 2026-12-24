"""demo_pipeline.py —— 系统架构 / 算法 Pipeline 与软硬件闭环框图（通栏）

画法要点：
  1. 英寸画布：坐标单位就是印刷英寸，方框和字号不随缩放走样
  2. 全图只有本文新增的通路（力觉编码器 + 反馈回路）用主色，其余全灰
  3. 输入在左、输出在右；容器底色分"策略"和"底层控制"两个频率域
  4. 连线上写信号内容和频率；编号圆标 ①②③ 留给图注逐条解释

内容是虚构的通用例子，不对应任何一篇论文。
运行：python examples/demo_pipeline.py   →  examples/demo_pipeline.pdf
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
C = S.C
fig = plt.figure(figsize=S.figsize("text", 2.35))
ax = D.canvas(fig)

y_img, y_txt, y_frc = 1.83, 1.18, 0.55               # 三条输入通路的中心高度

# ---- 输入（左）：真实缩略图、带引号的指令、原始力信号 ----
img = D.image_slot(ax, 0.06, 1.52, 0.86, 0.62, caption="RGB image", tag="30 Hz")
txt = D.box(ax, 0.06, 1.02, 0.86, 0.32, "“insert the plug”", role="data")
frc = D.box(ax, 0.06, 0.30, 0.86, 0.50, role="data")
ax.text(0.11, 0.75, "Wrist F/T", ha="left", va="top", fontsize=S.FS["annot"], zorder=5)
ax.text(0.87, 0.75, "1 kHz", ha="right", va="top", fontsize=S.FS["annot"], color=S.TEXT["gray_mid"], zorder=5)
t = np.linspace(0, 1, 120)
sig = 0.02 * np.sin(40 * t) + 0.55 * (t > 0.45) * np.exp(-((t - 0.52) / 0.05) ** 2) + 0.28 * (t > 0.5)
ax.plot(0.12 + 0.74 * t, 0.36 + 0.26 * sig / sig.max(), color=C["ours"], lw=0.9, zorder=5)

# ---- 策略容器（10 Hz）----
D.container(ax, 1.18, 0.22, 3.16, 2.05, title="Policy · 10 Hz", tint="gray")
enc_v = D.box(ax, 1.30, y_img - 0.17, 0.80, 0.34, "Vision encoder")
enc_t = D.box(ax, 1.30, y_txt - 0.17, 0.80, 0.34, "Text encoder")
enc_f = D.box(ax, 1.30, y_frc - 0.17, 0.80, 0.34, "Force encoder", role="new")   # 本文新增
trunk = D.box(ax, 2.86, 0.32, 0.68, 1.68, "Transformer\nbackbone")
head = D.box(ax, 3.70, y_txt - 0.25, 0.52, 0.50, "Action\nhead")

for src, enc, y in [(img, enc_v, y_img), (txt, enc_t, y_txt), (frc, enc_f, y_frc)]:
    D.arrow(ax, (0.92, y), enc["l"])
for enc, y, col in [(enc_v, y_img, C["gray_mid"]), (enc_t, y_txt, C["gray_mid"]), (enc_f, y_frc, C["ours"])]:
    D.arrow(ax, enc["r"], (2.86, y), color=col if col == C["ours"] else None)
    D.pills(ax, 2.25, y, n=3, color=col)                 # 药丸压在连线上：表示一串 token
D.arrow(ax, trunk["r"][0:1] + (y_txt,), head["l"])

# ---- 底层控制容器（1 kHz）与机器人 ----
D.container(ax, 4.98, 0.81, 1.02, 0.99, title="Control · 1 kHz", tint="gray")
ctrl = D.box(ax, 5.08, y_txt - 0.25, 0.82, 0.50, "Impedance\ncontroller")
robot = D.image_slot(ax, 6.30, y_txt - 0.30, 0.78, 0.60, caption="Robot", placeholder=None)
D.arrow(ax, head["r"], (5.08, y_txt), text="pose + force\ntargets", text_dy=0.05,
        text_kw=dict(linespacing=1.1))
ctrl_y = ctrl["r"][1]
D.arrow(ax, (5.90, ctrl_y), (6.30, ctrl_y), text="torque", text_dy=0.04)

# ---- 反馈回路：与新增模块同色，是这张图的第二个主角 ----
D.route(ax, [(6.69, y_txt - 0.30), (6.69, 0.10), (0.49, 0.10), (0.49, 0.30)], color=C["ours"], lw=1.2,
        text="measured wrench", text_at=(3.60, 0.10))

# ---- 编号圆标：图注里按 ①②③ 逐条解释 ----
D.badge(ax, 1.30, y_frc + 0.17, 1, color=C["ours"])
D.badge(ax, 3.70, y_txt + 0.25, 2)
D.badge(ax, 5.08, y_txt + 0.25, 3)

out = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out, strict=True, min_pt=6.0)     # 图像位的角标和时间戳允许 6.5 pt
print("saved", out)
