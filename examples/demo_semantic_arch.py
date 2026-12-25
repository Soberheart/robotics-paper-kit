"""demo_semantic_arch.py —— 顶刊三层莫兰迪语义色系统框图 + 压暗轨迹定量对比（通栏）

对标论文风格：Stanford / MIT / Berkeley IEEE T-RO & RSS 长程操作架构图 + 荧光渐变轨迹叠加

画法要点：
  1. 左区 (a) 采用三层莫兰迪粉彩语义分区（Agent 蜜桃橘 / Bridge 鼠尾草绿 / Robot 天空蓝），零粗黑外框
  2. Agent 层嵌等宽字体 JSON 状态块；Bridge 层直嵌微缩双峰先验分布曲线 p(a|s)；右下角放显式三层图例 + ①→④ 阶段箭头图例
  3. 右区 (b) 并列压暗 35% 的真机场景底图，叠加紫→青→黄时间渐变末端轨迹与黑底黄字 Strokes: 40 vs. Strokes: 8 定量胶囊
  4. 英寸画布 1:1 出图，导出矢量 PDF 与 300 DPI PNG，通过 strict=True 体检

内容是虚构的通用例子，不对应任何一篇论文。
运行：python examples/demo_semantic_arch.py   →  examples/demo_semantic_arch.pdf / .png
"""
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import BoxStyle, Circle, Ellipse, FancyBboxPatch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import style_setup as S   # noqa: E402
import schematic as D     # noqa: E402


def _phase_badge(ax, x, y, num, color, r=0.062, zorder=7):
    """与右下角阶段图例一一对应的彩色编号圆标。"""
    ax.add_patch(Circle((x, y), r, fc="#FFFFFF", ec=color, lw=0.8, zorder=zorder))
    ax.text(x, y, str(num), ha="center", va="center_baseline",
            fontsize=6.1, fontweight="bold", color=color, zorder=zorder + 1)


def _draw_rgbd_insets(ax, x, y, w, h):
    """在感知模块内画一对轻量矢量语义分割示意图（左白底彩块）与深度边缘图（右暗底轮廓）。"""
    hw = (w - 0.06) / 2
    # 左：RGB 实例分割示意
    ax.add_patch(Rectangle((x, y), hw, h, fc="#FFFFFF", ec="#9BBCE0", lw=0.55, zorder=4))
    objs = [(0.28, 0.54, 0.24, 0.34, "#A9CCE3", "#2E86C1"),
            (0.68, 0.62, 0.20, 0.28, "#F5CBA7", "#CA6F1E"),
            (0.62, 0.24, 0.26, 0.16, "#F9E79F", "#B7950B")]
    for u, v, rw, rh, fc, ec in objs:
        ax.add_patch(Ellipse((x + u * hw, y + v * h), rw * hw, rh * h,
                             fc=fc, ec=ec, lw=0.6, zorder=5))
    # 右：Depth 边缘轮廓示意
    rx = x + hw + 0.06
    ax.add_patch(Rectangle((rx, y), hw, h, fc="#1D2228", ec="#5C768D", lw=0.55, zorder=4))
    for u, v, rw, rh, _, ec in objs:
        ax.add_patch(Ellipse((rx + u * hw, y + v * h), rw * hw, rh * h,
                             fc="none", ec=ec, lw=0.75, zorder=5))


S.use(columnwidth_pt=252.0, textwidth_pt=516.0)
MT = S.MORANDI_TIERS
PH = S.MORANDI_PHASES
fig = plt.figure(figsize=S.figsize("text", 2.96))
ax = D.canvas(fig)

# 顶部面板标题
ax.text(0.06, 2.83, "a  Three-Tier Agentic Manipulation Architecture",
        ha="left", va="center", fontsize=8.0, fontweight="bold", color=S.C["ink"])
ax.text(5.26, 2.83, "b  Gripper Trajectory Rollout",
        ha="left", va="center", fontsize=8.0, fontweight="bold", color=S.C["ink"])

# ===========================================================================
# (a) 左区：三层莫兰迪语义色系统框图
# ===========================================================================

# ---- 层级 1：Agent Level（左列，蜜桃橘）----
ax.add_patch(FancyBboxPatch((0.06, 0.06), 1.64, 2.66,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.08),
                            fc=MT["agent"]["bg"], ec=MT["agent"]["ec"], lw=0.7, zorder=0))
ax.text(0.14, 2.62, "Agent Level · Symbolic", ha="left", va="center",
        fontsize=6.8, fontweight="bold", color=MT["agent"]["tc"])

cmd_box = D.box(ax, 0.14, 2.04, 1.48, 0.44, "Task Command & Tools\n“Tidy table into bowls”",
                role="agent", fontsize=6.4, radius=0.05)
vlm_box = D.box(ax, 0.14, 1.42, 1.48, 0.44, "VLM Operational Graph\n& Subgoal Planner",
                role="agent", fontsize=6.4, weight="bold", radius=0.05)

# 等宽 JSON 状态图模块
D.box(ax, 0.14, 0.14, 1.48, 1.10, "", role="agent", radius=0.05)
ax.text(0.88, 1.14, "Semantic State Graph", ha="center", va="center",
        fontsize=6.4, fontweight="bold", color=S.C["ink"], zorder=4)
ax.add_patch(FancyBboxPatch((0.20, 0.21), 1.36, 0.82,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.03),
                            fc="#FFFFFF", ec="#3B4046", lw=0.65, zorder=4))
json_lines = [
    '{"obj": "red_mug",',
    ' "goal": "blue_bowl",',
    ' "pose": [0.42,-0.15],',
    ' "state": "verified"}',
]
for idx, line in enumerate(json_lines):
    ax.text(0.24, 0.90 - idx * 0.185, line, ha="left", va="center",
            fontsize=6.0, family="monospace", color="#212529", zorder=5)

# ---- 层级 2：Robot Level（中列，天空蓝）----
ax.add_patch(FancyBboxPatch((1.84, 0.06), 1.58, 2.66,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.08),
                            fc=MT["robot"]["bg"], ec=MT["robot"]["ec"], lw=0.7, zorder=0))
ax.text(1.92, 2.62, "Robot Level · Execution", ha="left", va="center",
        fontsize=6.8, fontweight="bold", color=MT["robot"]["tc"])

D.box(ax, 1.92, 1.86, 1.42, 0.62, "", role="robot", radius=0.05)
ax.text(2.63, 2.38, "Wrist RGB-D Perception", ha="center", va="center",
        fontsize=6.4, fontweight="bold", color=S.C["ink"], zorder=4)
_draw_rgbd_insets(ax, 1.99, 1.92, 1.28, 0.36)

exec_box = D.box(ax, 1.92, 1.24, 1.42, 0.44, "Verified Skill Executor\n(1 kHz impedance)",
                 role="robot", fontsize=6.4, weight="bold", radius=0.05)

D.box(ax, 1.92, 0.14, 1.42, 0.92, "", role="robot", radius=0.05)
ax.text(2.63, 0.96, "Sequential Closed-Loop", ha="center", va="center",
        fontsize=6.4, fontweight="bold", color=S.C["ink"], zorder=4)
for idx, s_lbl in enumerate(["Reach", "Grasp", "Place"]):
    sx = 1.98 + idx * 0.45
    ax.add_patch(FancyBboxPatch((sx, 0.36), 0.39, 0.46,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.03),
                                fc="#FFFFFF", ec="#89B4DC", lw=0.55, zorder=4))
    # 简明夹爪+目标碗矢量缩略示意
    ax.plot([sx + 0.19, sx + 0.19], [0.76, 0.63 - idx * 0.04], color="#39424A", lw=1.2, zorder=5)
    ax.add_patch(Ellipse((sx + 0.20, 0.46), 0.22, 0.10, fc="#B9D9F4", ec="#3A7CA5", lw=0.6, zorder=5))
    ax.add_patch(Circle((sx + 0.16 + idx * 0.02, 0.56 - idx * 0.04), 0.035,
                        fc="#E58F65", ec="none", zorder=6))
    ax.text(sx + 0.195, 0.24, s_lbl, ha="center", va="center",
            fontsize=6.1, color=S.C["ink"], zorder=5)
    if idx < 2:
        D.arrow(ax, (sx + 0.395, 0.59), (sx + 0.445, 0.59), color=PH[2]["color"], lw=0.8, head=4.2)

# ---- 层级 3：Bridge Level（右上列，鼠尾草绿 + 内嵌微缩概率先验曲线）----
ax.add_patch(FancyBboxPatch((3.56, 1.24), 1.54, 1.48,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.08),
                            fc=MT["bridge"]["bg"], ec=MT["bridge"]["ec"], lw=0.7, zorder=0))
ax.text(3.64, 2.62, "Bridge Level · Priors", ha="left", va="center",
        fontsize=6.8, fontweight="bold", color=MT["bridge"]["tc"])

D.box(ax, 3.64, 2.22, 1.38, 0.28, "Collision-Free Motion",
      role="bridge", fontsize=6.3, weight="bold", radius=0.05)

# 内嵌微缩双峰概率分布先验模块（让数学直觉直接长在框图里）
D.box(ax, 3.64, 1.62, 1.38, 0.52, "", role="bridge", radius=0.05)
ax.text(4.33, 2.04, "Affordance Prior p(a|s)", ha="center", va="center",
        fontsize=6.2, fontweight="bold", color=S.C["ink"], zorder=4)
tt = np.linspace(0, 1, 90)
kde = 0.38 * np.exp(-((tt - 0.28) / 0.11) ** 2) + 0.92 * np.exp(-((tt - 0.70) / 0.12) ** 2)
kx = 3.74 + 1.18 * tt
ky0 = 1.69
ky = ky0 + 0.23 * kde
ax.fill_between(kx, ky0, ky, color="#9FD3A8", alpha=0.65, lw=0, zorder=4)
ax.plot(kx, ky, color="#23532B", lw=1.1, zorder=5)
ax.plot([3.72, 4.94], [ky0, ky0], color="#6E9E76", lw=0.55, ls=(0, (2, 1.5)), zorder=4)
peak_x = 3.74 + 1.18 * 0.70
ax.add_patch(Circle((peak_x, ky0 + 0.23 * 0.92), 0.024, fc="#23532B", ec="#FFFFFF", lw=0.5, zorder=6))

D.box(ax, 3.64, 1.30, 1.38, 0.25, "Failure Recovery Gate",
      role="bridge", fontsize=6.3, radius=0.05)

# ---- 右下角显式三层莫兰迪语义图例 + ①→④ 阶段箭头图例 ----
D.tier_legend(ax, 3.56, 0.06, 1.54, 1.10, zorder=3)

# ---- 跨层级 ① → ④ 彩色编号数据流箭头 ----
# ① State Graph Init（感知与指令 → JSON 状态图）
D.arrow(ax, (1.92, 2.22), (1.62, 2.22), color=PH[0]["color"], lw=0.95, head=5.2)
D.arrow(ax, (0.88, 2.04), (0.88, 1.86), color=PH[0]["color"], lw=0.95, head=5.2)
D.arrow(ax, (0.88, 1.42), (0.88, 1.24), color=PH[0]["color"], lw=0.95, head=5.2)
_phase_badge(ax, 1.77, 2.34, "1", PH[0]["color"])

# ② VLM Planning（VLM 规划 → 执行器）
D.arrow(ax, (1.62, 1.56), (1.92, 1.56), color=PH[1]["color"], lw=1.0, head=5.2)
_phase_badge(ax, 1.77, 1.69, "2", PH[1]["color"])

# ③ Skill Execution（执行器 ↔ Bridge 先验 → 闭环动作序列）
D.arrow(ax, (3.34, 1.52), (3.64, 1.52), color=PH[2]["color"], lw=1.0, head=5.2)
D.arrow(ax, (2.63, 1.24), (2.63, 1.06), color=PH[2]["color"], lw=1.0, head=5.2)
_phase_badge(ax, 3.47, 1.65, "3", PH[2]["color"])

# ④ Verify & Recover（Bridge 校验与状态反馈 → VLM 重规划）
D.arrow(ax, (3.64, 1.38), (3.34, 1.38), color=PH[3]["color"], lw=0.95, head=5.2)
D.arrow(ax, (1.92, 1.36), (1.62, 1.36), color=PH[3]["color"], lw=0.95, head=5.2)
_phase_badge(ax, 1.77, 1.23, "4", PH[3]["color"])

# ===========================================================================
# (b) 右区：压暗真机底图 + 荧光时间渐变轨迹 + Strokes 定量胶囊对比
# ===========================================================================
zig_zag_pts = [
    (0.22, 0.72), (0.24, 0.30), (0.31, 0.46), (0.35, 0.24),
    (0.42, 0.56), (0.40, 0.26), (0.50, 0.58), (0.47, 0.28),
    (0.57, 0.48), (0.53, 0.27), (0.45, 0.50),
]
D.trajectory_overlay(
    ax, 5.26, 1.44, 1.83, 1.28,
    points=zig_zag_pts,
    strokes_text="Strokes: 40",
    end_kind="cross",
    start_offset=(0.02, 0.12),
    end_offset=(-0.02, 0.12),
    caption="Baseline: zig-zag retries",
)

smooth_pts = [
    (0.22, 0.72), (0.27, 0.33), (0.42, 0.52),
    (0.58, 0.56), (0.70, 0.46), (0.77, 0.33),
]
D.trajectory_overlay(
    ax, 5.26, 0.06, 1.83, 1.28,
    points=smooth_pts,
    strokes_text="Strokes: 8",
    end_kind="star",
    start_offset=(0.02, 0.12),
    end_offset=(0.0, 0.13),
    caption="Ours: smooth 1-shot arc",
    border=S.OATMEAL_BENTO["world_fc"],
)

out_pdf = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out_pdf, strict=True, min_pt=6.0)
fig.savefig(out_pdf.with_suffix(".png"), dpi=300)
print("saved", out_pdf)
