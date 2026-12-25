"""demo_bento_vla.py —— 2026 具身大模型暖米灰 Bento 全景 Overview（通栏）

对标论文风格：Physical Intelligence π0 (2025)、Stanford OpenVLA / LIBERO 生态及硅谷具身基础模型 Tech Report

画法要点：
  1. 燕麦暖米灰圆角卡片（#EFECE4）+ 1 pt 极细虚线十字无外框分割，告别工科粗黑框
  2. 左栏 General Robot Data → 中上 Pre-Training / Post-Training 双卡（配纯矢量火焰/雪花状态标与 DPO 偏好对）
  3. 中下 Evaluation 卡内嵌 3 张圆顶无轴框微柱图（D.rounded_bar_card，3 个干净 Y 轴刻度 + 底部紧凑图例）
  4. 右栏纯白底跨本体硬件矢量剪影卡 + 底栏 Sim & Real 4 帧部署时间轴（t=0 → Grab → Move → Place）
  5. 英寸画布 1:1 出图，导出矢量 PDF 与 300 DPI PNG，零 Type 3 字体、零缺字重叠

内容是虚构的通用例子，不对应任何一篇论文。
运行：python examples/demo_bento_vla.py   →  examples/demo_bento_vla.pdf / .png
"""
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import BoxStyle, Circle, FancyBboxPatch, Polygon

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import style_setup as S   # noqa: E402
import schematic as D     # noqa: E402


def _mini_scene(seed, tint=(0.86, 0.84, 0.80), w_px=280, h_px=190):
    """生成 >=300 PPI 的合成机器人操作缩略图（避免单调灰叉，保持 100% 原创矢量/合成像素）。"""
    rng = np.random.default_rng(seed)
    uu, vv = np.meshgrid(np.linspace(0, 1, w_px), np.linspace(0, 1, h_px))
    bg = np.ones((h_px, w_px, 3)) * np.array(tint)[None, None, :]
    bg *= (0.96 - 0.12 * vv)[..., None]
    # 桌面
    tbl = vv > 0.46
    bg[tbl] = np.array([0.78, 0.74, 0.67]) * (1.02 - 0.18 * vv[tbl])[..., None]
    # 简易机械臂连杆剪影
    arm_x = 0.25 + 0.35 * (seed % 3) * 0.35
    link = (np.abs((uu - arm_x) + 0.38 * (vv - 0.12)) < 0.055) & (vv < 0.66)
    bg[link] = np.array([0.26, 0.29, 0.33])
    # 桌面物体色块
    palette = [(0.82, 0.42, 0.32), (0.28, 0.56, 0.48), (0.88, 0.68, 0.24), (0.38, 0.50, 0.74)]
    for k in range(3):
        cx = 0.26 + 0.24 * k + rng.uniform(-0.04, 0.04)
        cy = 0.66 + rng.uniform(-0.06, 0.07)
        m = ((uu - cx) / 0.075) ** 2 + ((vv - cy) / 0.095) ** 2 < 1.0
        bg[m] = palette[(seed + k) % len(palette)]
    return np.clip(bg, 0.0, 1.0)


def _rollout_scene(step_k, mode="sim", w_px=260, h_px=180):
    """生成 t=0 → Grab → Move → Place 连贯四帧合成操作画面（>=300 PPI）。"""
    uu, vv = np.meshgrid(np.linspace(0, 1, w_px), np.linspace(0, 1, h_px))
    tint = (0.82, 0.86, 0.91) if mode == "sim" else (0.88, 0.86, 0.82)
    bg = np.ones((h_px, w_px, 3)) * np.array(tint)[None, None, :] * (0.97 - 0.10 * vv)[..., None]
    tbl = vv > 0.48
    tbl_col = np.array([0.70, 0.73, 0.77]) if mode == "sim" else np.array([0.78, 0.74, 0.67])
    bg[tbl] = tbl_col * (1.02 - 0.16 * vv[tbl])[..., None]

    # 目标容器/参照物固定在右侧 (0.72, 0.72)，被操作物随 step_k 从左侧移向目标
    goal_m = ((uu - 0.73) / 0.13) ** 2 + ((vv - 0.73) / 0.085) ** 2 < 1.0
    bg[goal_m] = (0.88, 0.58, 0.22) if mode == "sim" else (0.76, 0.82, 0.78)

    obj_pos = [(0.28, 0.70), (0.28, 0.68), (0.50, 0.46), (0.69, 0.67)][step_k]
    ee_pos = [(0.24, 0.40), (0.28, 0.60), (0.50, 0.38), (0.69, 0.57)][step_k]

    # 机械臂连杆指向末端 ee_pos
    sh_x, sh_y = 0.16, 0.06
    t_seg = np.clip(((uu - sh_x) * (ee_pos[0] - sh_x) + (vv - sh_y) * (ee_pos[1] - sh_y)) /
                    max((ee_pos[0] - sh_x) ** 2 + (ee_pos[1] - sh_y) ** 2, 1e-4), 0.0, 1.0)
    dist = np.hypot(uu - (sh_x + t_seg * (ee_pos[0] - sh_x)),
                    vv - (sh_y + t_seg * (ee_pos[1] - sh_y)))
    bg[dist < 0.042] = np.array([0.27, 0.31, 0.36])

    obj_m = ((uu - obj_pos[0]) / 0.075) ** 2 + ((vv - obj_pos[1]) / 0.095) ** 2 < 1.0
    bg[obj_m] = (0.24, 0.52, 0.76) if mode == "sim" else (0.82, 0.36, 0.30)
    return np.clip(bg, 0.0, 1.0)


def _floating_tab(ax, cx, cy, w, h, text, fc, ec, fontsize=7.1, zorder=4):
    """卡片顶边居中悬浮圆角标题签。"""
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.045),
                                fc=fc, ec=ec, lw=0.6, zorder=zorder))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fontsize,
            fontweight="bold", color=S.C["ink"], zorder=zorder + 1)


def _vector_check(ax, x, y, size=0.065, color="#2E7D32", zorder=6):
    """纯矢量对勾（不依赖特殊字体字形）。"""
    ax.plot([x - size * 0.55, x - size * 0.12, x + size * 0.62],
            [y - size * 0.02, y - size * 0.48, y + size * 0.48],
            color=color, lw=1.25, solid_capstyle="round", solid_joinstyle="round", zorder=zorder)


def _vector_robot_emblem(ax, cx, cy):
    """标题左侧极简几何机器人矢量徽标。"""
    teal = "#234E5B"
    amber = "#F3C45A"
    # 底座三脚支架
    ax.plot([cx - 0.11, cx, cx + 0.11], [cy - 0.11, cy - 0.02, cy - 0.11],
            color=teal, lw=1.4, solid_capstyle="round", zorder=4)
    ax.add_patch(Circle((cx, cy - 0.03), 0.045, fc=amber, ec=teal, lw=1.0, zorder=5))
    # 圆角头部与天线
    ax.add_patch(FancyBboxPatch((cx - 0.075, cy + 0.01), 0.15, 0.095,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.035),
                                fc=amber, ec=teal, lw=1.0, zorder=5))
    ax.plot([cx, cx], [cy + 0.105, cy + 0.14], color=teal, lw=1.1, zorder=4)
    ax.add_patch(Circle((cx, cy + 0.145), 0.016, fc=teal, ec="none", zorder=5))
    ax.add_patch(Circle((cx - 0.032, cy + 0.058), 0.014, fc=teal, ec="none", zorder=6))
    ax.add_patch(Circle((cx + 0.032, cy + 0.058), 0.014, fc=teal, ec="none", zorder=6))


def _draw_arm_silhouette(ax, cx, base_y, style="7dof"):
    """纯白硬件卡内的几何机械臂矢量剪影。"""
    dark, mid, light = "#2E3338", "#596068", "#9AA1A9"
    # 底座
    ax.add_patch(FancyBboxPatch((cx - 0.16, base_y), 0.32, 0.055,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.015),
                                fc=dark, ec="none", zorder=4))
    if style == "7dof":
        pts = [(cx - 0.04, base_y + 0.05), (cx - 0.16, base_y + 0.23),
               (cx + 0.06, base_y + 0.42), (cx + 0.15, base_y + 0.32)]
    else:
        pts = [(cx - 0.06, base_y + 0.05), (cx + 0.13, base_y + 0.20),
               (cx - 0.08, base_y + 0.36), (cx + 0.10, base_y + 0.42)]
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        ax.plot([x0, x1], [y0, y1], color=mid, lw=4.2, solid_capstyle="round", zorder=4)
        ax.plot([x0, x1], [y0, y1], color=light, lw=1.4, solid_capstyle="round", zorder=5)
    for px, py in pts[:-1]:
        ax.add_patch(Circle((px, py), 0.035, fc=dark, ec="#FFFFFF", lw=0.5, zorder=6))
    # 末端夹爪
    gx, gy = pts[-1]
    ax.plot([gx, gx + 0.06], [gy, gy + 0.035], color=dark, lw=1.5, solid_capstyle="round", zorder=6)
    ax.plot([gx, gx + 0.06], [gy, gy - 0.035], color=dark, lw=1.5, solid_capstyle="round", zorder=6)


S.use(columnwidth_pt=252.0, textwidth_pt=516.0)
OB = S.OATMEAL_BENTO
fig = plt.figure(figsize=S.figsize("text", 3.52))
ax = D.canvas(fig)

# ---- 顶部几何徽标 + 基础模型总标题 ----
_vector_robot_emblem(ax, 1.88, 3.34)
ax.text(2.08, 3.34, "Reward-Aligned Vision-Language-Action Model",
        ha="left", va="center", fontsize=9.0, fontweight="bold", color="#34373C")

# ---- 左栏：General Robot Data ----
ax.add_patch(FancyBboxPatch((0.05, 0.90), 1.03, 2.22,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.09),
                            fc=OB["dock_fc"], ec=OB["dock_ec"], lw=0.6, zorder=0))
ax.text(0.565, 2.95, "General\nRobot Data", ha="center", va="center",
        fontsize=7.1, fontweight="bold", color=S.C["ink"], linespacing=1.15)
for idx, (lbl, yy) in enumerate([("OXE-Real", 2.38), ("Tabletop", 1.94),
                                 ("Bimanual", 1.50), ("Articulated", 1.06)]):
    D.image_slot(ax, 0.13, yy, 0.87, 0.37, image=_mini_scene(idx + 1), tag=lbl, zorder=2)
ax.text(0.565, 0.97, "950k trajs · 14 robots", ha="center", va="center",
        fontsize=6.1, fontweight="bold", color=OB["backbone_ec"])
D.arrow(ax, (1.08, 2.48), (1.22, 2.48), color=S.C["gray_dark"], lw=1.0)

# ---- 极细虚线无外框十字分割（Pre-Training | Post-Training / Evaluation）----
ax.plot([3.40, 3.40], [1.94, 3.16], color=OB["divider"], lw=0.75, ls=(0, (3, 2)), zorder=1)
ax.plot([1.22, 5.92], [1.89, 1.89], color=OB["divider"], lw=0.75, ls=(0, (3, 2)), zorder=1)

# ---- 中上左卡：Pre-Training（暖米灰容器 + 可训练火焰标）----
ax.add_patch(FancyBboxPatch((1.22, 1.94), 2.12, 1.18,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.09),
                            fc=OB["card_fc"], ec=OB["card_ec"], lw=0.6, zorder=0))
_floating_tab(ax, 2.28, 3.12, 1.04, 0.16, "Pre-Training", OB["card_fc"], OB["card_ec"])

dec_pre = D.box(ax, 1.66, 2.83, 0.88, 0.16, "FAST+ Decoder", role="amber",
                fontsize=6.1, weight="bold", radius=0.05)
D.pills(ax, 1.76, 2.74, n=4, color="#C87A3B", w=0.14, h=0.042, gap=0.028)
ax.text(2.96, 2.90, "Action", ha="center", va="center",
        fontsize=6.1, fontweight="bold", color=OB["expert_ec"])
D.arrow(ax, (2.54, 2.91), (2.74, 2.91), color=OB["expert_ec"], lw=0.85, head=5.0)

vla_pre = D.box(ax, 1.31, 2.33, 1.03, 0.35, "   VLA Base", role="lilac",
                fontsize=7.0, weight="bold", radius=0.06)
D.train_badge(ax, 1.44, 2.51, mode="train", size=0.115)

exp_pre = D.box(ax, 2.40, 2.33, 0.86, 0.35, "Flow Action\nExpert", role="amber",
                fontsize=6.2, weight="bold", radius=0.06)
D.train_badge(ax, 3.15, 2.42, mode="train", size=0.095)
D.arrow(ax, (2.83, 2.68), (2.83, 2.82), color=OB["expert_ec"], lw=0.85, head=5.0)

ins_pre = D.box(ax, 1.31, 2.00, 1.25, 0.23, "“Place soda can in bin”",
                role="oatmeal_inset", fontsize=6.1, radius=0.04)
obs_pre = D.image_slot(ax, 2.76, 2.00, 0.50, 0.25, image=_mini_scene(7), placeholder="", zorder=3)
D.arrow(ax, (1.82, 2.23), (1.82, 2.33), color=S.C["gray_dark"], lw=0.8, head=4.8)
D.route(ax, [(2.76, 2.13), (2.66, 2.13), (2.66, 2.33)], color=OB["coral"], lw=0.85, head=4.8)

# ---- 中上右卡：Post-Training（世界模型 + 冻结编码器雪花标 + DPO 偏好对）----
ax.add_patch(FancyBboxPatch((3.46, 1.94), 2.46, 1.18,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.09),
                            fc=OB["card_fc"], ec=OB["card_ec"], lw=0.6, zorder=0))
_floating_tab(ax, 4.69, 3.12, 1.08, 0.16, "Post-Training", OB["card_fc"], OB["card_ec"])

D.box(ax, 3.55, 2.83, 0.80, 0.16, "FAST+ Decoder", role="amber",
      fontsize=6.0, weight="bold", radius=0.05)
ax.text(4.65, 2.91, "Rollouts", ha="center", va="center",
        fontsize=6.0, fontweight="bold", color=OB["expert_ec"])
D.route(ax, [(4.35, 2.86), (4.76, 2.86), (4.76, 2.72), (4.86, 2.72)],
        color=OB["expert_ec"], lw=0.85, head=4.8)

D.box(ax, 3.54, 2.36, 0.68, 0.36, "  VLA-1.5", role="lilac",
      fontsize=6.6, weight="bold", radius=0.06)
D.train_badge(ax, 3.64, 2.63, mode="train", size=0.095)

D.box(ax, 4.26, 2.36, 0.54, 0.36, "Flow\nExpert", role="amber",
      fontsize=6.1, weight="bold", radius=0.06)
D.train_badge(ax, 4.71, 2.45, mode="train", size=0.088)

wm = D.box(ax, 4.86, 2.52, 0.48, 0.30, "World\nModel", role="world",
           fontsize=6.1, weight="bold", radius=0.05)
venc = D.box(ax, 5.40, 2.52, 0.45, 0.30, "", role="slate", radius=0.05)
ax.text(5.63, 2.61, "V-Enc", ha="center", va="center",
        fontsize=6.1, fontweight="bold", color="#243B4A", zorder=5)
D.train_badge(ax, 5.50, 2.74, mode="frozen", size=0.088)
D.image_slot(ax, 5.40, 2.88, 0.45, 0.18, image=_mini_scene(9), placeholder="", zorder=3)
D.arrow(ax, (5.625, 2.88), (5.625, 2.82), color=OB["slate_ec"], lw=0.75, head=3.8)
D.arrow(ax, (5.40, 2.67), (5.34, 2.67), color=OB["slate_ec"], lw=0.8, head=4.5)

D.box(ax, 3.54, 2.00, 1.02, 0.25, "Goal-conditioned\naction rollouts",
      role="oatmeal_inset", fontsize=6.0, radius=0.04)
D.arrow(ax, (3.92, 2.25), (3.92, 2.36), color=S.C["gray_dark"], lw=0.8, head=4.5)

# DPO Preference Pairs 嵌入框
ax.add_patch(FancyBboxPatch((4.86, 2.00), 0.99, 0.43,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.04),
                            fc=OB["inset_fc"], ec=OB["card_ec"], lw=0.5, zorder=2))
ax.text(5.355, 2.34, "Preference Pairs", ha="center", va="center",
        fontsize=6.0, fontweight="bold", color=S.C["ink"], zorder=3)
ax.text(5.355, 2.20, "(a+, a-) rollouts", ha="center", va="center",
        fontsize=6.0, family="monospace", fontweight="bold", color=OB["world_fc"], zorder=3)
ax.text(5.355, 2.07, "Winner > Loser", ha="center", va="center",
        fontsize=6.0, color=S.C["gray_dark"], zorder=3)
D.arrow(ax, (5.10, 2.52), (5.10, 2.43), color=OB["world_fc"], lw=0.8, head=4.5)
D.route(ax, [(4.86, 2.13), (4.67, 2.13), (4.67, 2.36)],
        color=OB["world_fc"], lw=0.85, ls=(0, (2.5, 1.8)), head=4.8)
ax.text(4.73, 2.24, "DPO", ha="center", va="center",
        fontsize=6.0, fontweight="bold", color=OB["world_fc"],
        bbox=dict(facecolor=OB["card_fc"], edgecolor="none", pad=0.6))

# ---- 中下卡：Evaluation（内嵌 3 张圆顶无轴框微柱卡）----
ax.add_patch(FancyBboxPatch((1.22, 0.90), 4.70, 0.94,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.09),
                            fc=OB["card_fc"], ec=OB["card_ec"], lw=0.6, zorder=0))
_floating_tab(ax, 3.57, 1.84, 0.94, 0.155, "Evaluation", OB["card_fc"], OB["card_ec"])

D.rounded_bar_card(
    ax, 1.29, 0.96, 1.48, 0.77,
    groups=["SR ↑", "Subgoal ↑"],
    values=[[24, 58, 76], [42, 74, 86]],
    series=["Base", "SFT", "Ours"],
    yticks=(0, 45, 90),
    title="Real Robot (%)", tag="7-DoF",
    colors=[OB["backbone_ec"], OB["world_mid"], OB["world_fc"]],
)
D.rounded_bar_card(
    ax, 2.83, 0.96, 1.48, 0.77,
    groups=["Distract ↓", "Unseen ↑"],
    values=[[68, 29, 12], [31, 55, 79]],
    series=["Base", "SFT", "Ours"],
    yticks=(0, 40, 80),
    title="Robustness (%)", tag="Clutter",
    colors=[OB["coral"], OB["world_mid"], OB["world_fc"]],
)
D.rounded_bar_card(
    ax, 4.37, 0.96, 1.48, 0.77,
    groups=["Spatial ↑", "Long ↑"],
    values=[[66, 78, 90], [54, 71, 86]],
    series=["SFT", "+WM", "+DPO"],
    yticks=(0, 50, 100),
    title="Post-Train (%)", tag="LIBERO",
    colors=[OB["backbone_ec"], OB["expert_ec"], OB["world_fc"]],
)

# ---- 右栏：Adapt to Embodiments（纯白硬件剪影双卡）----
D.arrow(ax, (5.92, 2.48), (6.01, 2.48), color=S.C["gray_dark"], lw=1.0)
ax.add_patch(FancyBboxPatch((6.01, 0.90), 1.08, 2.22,
                            boxstyle=BoxStyle("Round", pad=0, rounding_size=0.09),
                            fc=OB["dock_fc"], ec=OB["dock_ec"], lw=0.6, zorder=0))
ax.text(6.55, 2.95, "Adapt to\nEmbodiments", ha="center", va="center",
        fontsize=7.0, fontweight="bold", color=S.C["ink"], linespacing=1.15)

for cy_box, arm_kind, arm_lbl in [(1.94, "7dof", "7-DoF Arm"), (0.98, "6dof", "6-DoF Tabletop")]:
    ax.add_patch(FancyBboxPatch((6.09, cy_box), 0.92, 0.82,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.06),
                                fc="#FFFFFF", ec="#E3DBE5", lw=0.55, zorder=2))
    _draw_arm_silhouette(ax, 6.55, cy_box + 0.22, style=arm_kind)
    ax.text(6.55, cy_box + 0.10, arm_lbl, ha="center", va="center",
            fontsize=6.3, fontweight="bold", color=S.C["gray_dark"], zorder=5)

# ---- 底栏双条带：Deployment in Simulation & Deployment in Real World ----
strips = [
    (0.05, 3.44, "Deployment in Simulation", "Move can\nnear orange", "sim"),
    (3.60, 3.49, "Deployment in Real World", "Sort fruit\ninto plate", "real"),
]
step_names = ["t = 0", "Grab", "Move", "Place"]
for sx, sw, stitle, prompt, rmode in strips:
    ax.add_patch(FancyBboxPatch((sx, 0.05), sw, 0.68,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.08),
                                fc=OB["dock_fc"], ec=OB["dock_ec"], lw=0.6, zorder=0))
    _floating_tab(ax, sx + sw / 2, 0.73, 1.58, 0.15, stitle, OB["dock_fc"], OB["dock_ec"], fontsize=6.5)
    ax.text(sx + 0.08, 0.38, prompt, ha="left", va="center",
            fontsize=6.2, color=S.C["gray_dark"], linespacing=1.15)
    x0 = sx + 0.78
    fw = (sw - 0.86 - 3 * 0.06) / 4
    for k, sname in enumerate(step_names):
        fx = x0 + k * (fw + 0.06)
        D.image_slot(ax, fx, 0.21, fw, 0.41, image=_rollout_scene(k, mode=rmode),
                     placeholder="", zorder=2)
        tx = fx + fw / 2 - (0.04 if k == 3 else 0.0)
        ax.text(tx, 0.12, sname, ha="center", va="center",
                fontsize=6.1, fontweight="bold" if k == 3 else "regular",
                color=OB["world_fc"] if k == 3 else S.C["gray_dark"])
        if k == 3:
            _vector_check(ax, tx + 0.22, 0.125, size=0.058, color=OB["world_fc"])

out_pdf = pathlib.Path(__file__).with_suffix(".pdf")
S.save(fig, out_pdf, strict=True, min_pt=6.0)
fig.savefig(out_pdf.with_suffix(".png"), dpi=300)
print("saved", out_pdf)
