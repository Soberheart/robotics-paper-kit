"""style_setup.py —— 机器人论文 Matplotlib 统一样式（跨会议复用）

用法（每个绘图脚本开头）：
    import matplotlib.pyplot as plt
    import style_setup as S

    S.use(columnwidth_pt=252.0, textwidth_pt=516.0)   # 填目标模板里 \\the\\columnwidth、\\the\\textwidth 的实测值
    fig, ax = plt.subplots(figsize=S.figsize("col", 2.4))   # 单栏宽，高 2.4 in
    ...
    S.save(fig, "figs/fig3_force_curve.pdf")          # 先体检再导出，页面宽度 = 栏宽
"""
from __future__ import annotations

import matplotlib as mpl
from cycler import cycler
from matplotlib.transforms import offset_copy

# ---------------------------------------------------------------------------
# 1. 版面宽度：不写死会议。先在目标 LaTeX 模板里实测，再传给 use() 或 set_page()
# ---------------------------------------------------------------------------
TEX_PT_PER_IN = 72.27   # TeX 的 pt：1 in = 72.27 pt（Matplotlib 字号用的是 1/72 in，两者不同）

# 三个基准档位（栏宽 pt, 版心宽 pt），只当起点用，开工前仍要实测
PRESETS = {
    "ieee_2col": (252.0, 516.0),    # IEEE 系双栏：3.49 / 7.14 in
    "cvpr_2col": (237.14, 496.86),  # CVPR 系双栏：3.28 / 6.88 in
    "wide_1col": (397.48, 397.48),  # 单栏宽版（NeurIPS / ICLR / CoRL 类）：5.50 in
}
_PAGE = {"col": 252.0 / TEX_PT_PER_IN, "text": 516.0 / TEX_PT_PER_IN}


def set_page(columnwidth_pt, textwidth_pt=None):
    """登记版面宽度（pt）。单栏版式只给一个数。"""
    _PAGE["col"] = columnwidth_pt / TEX_PT_PER_IN
    _PAGE["text"] = (textwidth_pt or columnwidth_pt) / TEX_PT_PER_IN


def figsize(width="col", height=None, aspect=0.68):
    """返回 1:1 印刷尺寸 (宽, 高)，单位 in。

    width : "col" 单栏 | "text" 通栏 | 0~1 的小数（占版心宽度的比例，单栏宽版排并列小图时用）
    height: 高度（in）；不给则按 aspect = 高 / 宽 计算
    """
    w = _PAGE.get(width) if isinstance(width, str) else float(width) * _PAGE["text"]
    return (w, height if height is not None else w * aspect)


# ---------------------------------------------------------------------------
# 2. 色彩系统：色盲友好；主对比双色在灰度下亮度差 ΔL* = 25
# ---------------------------------------------------------------------------
C = {
    "ours": "#004488",        # 主色：本文方法 / 条件 A（深蓝，L* 29）
    "base": "#D55E00",        # 对比色：关键基线 / 条件 B（朱红，L* 54）
    "third": "#009988",       # 第 3 个身份色，只在必须时用（青绿，L* 57）
    "accent": "#DDAA33",      # 强调色：高亮框、底带、图像上的标注；不用于细线和文字
    "pos": "#009988",         # 语义色·正向（提升 / 成功）
    "neg": "#CC3311",         # 语义色·负向（下降 / 失败）；不与 base 同图出现
    "ink": "#222222",         # 文字、坐标轴
    "gray_dark": "#595959",   # 次要文字、引线
    "gray_mid": "#8C8C8C",    # 其他基线的数据标记、参照线
    "gray_light": "#C8C8C8",  # 非主角柱体的填充
    "grid": "#E6E6E6",        # 网格、底纹
}
# 用系列颜色写文字时换成这些加深色，保证与白底对比度 >= 4.5:1
TEXT = {"ours": "#004488", "base": "#B85100", "third": "#00807A",
        "pos": "#00807A", "neg": "#CC3311", "gray_mid": "#6B6B6B"}

# 2026 北美具身大模型暖米灰 Bento 语义色板（对标 π0 / OpenVLA / 硅谷 Foundation-Model Tech Report）
OATMEAL_BENTO = {
    "card_fc": "#EFECE4",       # 燕麦暖米灰主卡片填充
    "card_ec": "#D6D1C4",       # 低对比暖灰卡片细边
    "inset_fc": "#F8F6F1",      # 卡片内部浅象牙嵌入底板（微柱图 / 指令框 / DPO 偏好框）
    "dock_fc": "#F1EAEF",       # 侧栏数据栈 / 底栏部署条带柔粉紫灰底
    "dock_ec": "#DECFE0",       # 侧栏 / 底栏细边
    "divider": "#C4BEB0",       # 极细虚线十字分割线
    "backbone_fc": "#E4D3EC",   # 丁香淡紫主干填充（VLM / VLA Backbone）
    "backbone_ec": "#6D597A",   # 丁香深紫描边与主干文字
    "expert_fc": "#F6D280",     # 蜂蜜琥珀动作专家 / 解码器填充
    "expert_ec": "#B8841E",     # 琥珀深棕金描边与文字
    "world_fc": "#3F7062",      # 深鼠尾草青绿（本文核心后训练 / 世界模型 / 主胜率柱）
    "world_mid": "#528D7C",     # 中阶青绿（次优变体 / 中间阶段柱）
    "world_soft": "#DCEBE6",    # 浅薄荷青绿（增益胶囊底色 / 表格 Improvement 行）
    "coral": "#D87A68",         # 低饱和珊瑚陶土红（基线对照 / 干扰误差 / 负样本）
    "coral_soft": "#F6E2DD",    # 浅珊瑚底色
    "slate_fc": "#C5D6E2",      # 冻结视觉编码器冷灰蓝填充
    "slate_ec": "#5A7D95",      # 冻结模块描边与雪花色
}

# 顶刊三层莫兰迪语义色架构色板（对标 Stanford / MIT T-RO & RSS 系统框图）
MORANDI_TIERS = {
    "agent": dict(fc="#FCE8DF", bg="#FFF6F1", ec="#E09F83", tc="#6E351D", label="Agent Level"),
    "bridge": dict(fc="#E4F2E6", bg="#F3FAF4", ec="#7BB284", tc="#23532B", label="Bridge Level"),
    "robot": dict(fc="#E3EFFA", bg="#F2F8FD", ec="#7BAEDB", tc="#1D4B73", label="Robot Level"),
}

# 顶刊多阶段数据流编号箭头色（① → ④ 跨层级闭环）
MORANDI_PHASES = [
    dict(num="1", color="#2B2B2B", label="State Graph Init"),
    dict(num="2", color="#D97F54", label="VLM Planning"),
    dict(num="3", color="#4688C2", label="Skill Execution"),
    dict(num="4", color="#9A56B2", label="Verify & Recover"),
]

# 颜色、线型、标记、填充四者同步变化，黑白打印和色弱视角下仍可区分
# 顺序固定：本文 → 关键基线 → 第 3 条 → 其余基线
SERIES = [
    dict(key="ours", ls="-", marker="o", filled=True),
    dict(key="base", ls=(0, (4, 2)), marker="s", filled=False),
    dict(key="third", ls=(0, (1, 1.2)), marker="^", filled=True),
    dict(key="gray_mid", ls=(0, (4, 1.5, 1, 1.5)), marker="D", filled=False),
]
HATCHES = ["", "////", "....", "xxxx"]   # 柱体填充纹理，顺序同上

# ---------------------------------------------------------------------------
# 3. 字号阶梯（pt，印刷 100% 尺寸）：全图只用这三档 + 面板字母
# ---------------------------------------------------------------------------
FS = {"label": 8.0,    # 子图标题、坐标轴标签
      "annot": 7.0,    # 直接标注、图例、图内注释
      "tick": 7.0,     # 刻度
      "panel": 9.0}    # 面板字母 (a)(b)，加粗
MIN_FS = 7.0           # 可读下限；6 pt 只留给图像条带内的时间戳、比例尺数字


def use(columnwidth_pt=None, textwidth_pt=None, base=8.0):
    """写入全局 rcParams。每个绘图脚本开头调用一次。

    base: 标题与轴标签字号。单栏 3.3–3.5 in 用 8；通栏或 5.5 in 宽版可用 9。
    """
    if columnwidth_pt is not None:
        set_page(columnwidth_pt, textwidth_pt)
    FS.update(label=base, annot=base - 1, tick=base - 1, panel=base + 1)
    mpl.rcParams.update({
        # ---- 字体：无衬线优先，缺字体时按顺序回退 ----
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans",
                            "Nimbus Sans", "DejaVu Sans"],
        "font.monospace": ["Consolas", "DejaVu Sans Mono",
                           "Liberation Mono", "Courier New"],
        "mathtext.fontset": "dejavusans",   # 公式符号也用无衬线
        "mathtext.default": "regular",      # 单位、下标不自动变斜体
        "axes.unicode_minus": True,         # 负号用 U+2212，而不是连字符
        "font.size": FS["annot"],
        "axes.titlesize": FS["label"],
        "axes.titleweight": "regular",
        "axes.titlelocation": "left",       # 结论式标题左对齐，从 y 轴上方起读
        "axes.titlepad": 4.0,
        "axes.labelsize": FS["label"],
        "axes.labelpad": 2.5,
        "xtick.labelsize": FS["tick"],
        "ytick.labelsize": FS["tick"],
        "legend.fontsize": FS["annot"],
        "figure.titlesize": FS["label"],
        # ---- 字体嵌入：TrueType（Type 42），不产生 Type 3 字体 ----
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
        # ---- 坐标轴与刻度：去掉上、右边框 ----
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.6,
        "axes.edgecolor": C["ink"],
        "axes.labelcolor": C["ink"],
        "text.color": C["ink"],
        "xtick.color": C["ink"],
        "ytick.color": C["ink"],
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.size": 2.5,
        "ytick.major.size": 2.5,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.minor.size": 1.5,
        "ytick.minor.size": 1.5,
        "xtick.minor.width": 0.4,
        "ytick.minor.width": 0.4,
        "xtick.major.pad": 2.0,
        "ytick.major.pad": 2.0,
        # ---- 轻量网格：只开 y 向，压在数据下面 ----
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "grid.color": C["grid"],
        "grid.linewidth": 0.5,
        "grid.linestyle": "-",
        # ---- 线、标记、误差棒、填充 ----
        "lines.linewidth": 1.3,
        "lines.markersize": 4.0,
        "lines.markeredgewidth": 0.7,
        "errorbar.capsize": 2.0,
        "patch.linewidth": 0.6,
        "hatch.linewidth": 0.5,
        "axes.prop_cycle": cycler(color=[C[s["key"]] for s in SERIES]),
        # ---- 图例：无框、紧凑（优先直接标注，图例只做兜底）----
        "legend.frameon": False,
        "legend.handlelength": 1.8,
        "legend.handletextpad": 0.5,
        "legend.labelspacing": 0.3,
        "legend.columnspacing": 1.0,
        "legend.borderaxespad": 0.2,
        # ---- 布局：画布尺寸就是印刷尺寸，由 constrained_layout 在画布内排版 ----
        "figure.figsize": figsize("col", 2.4),
        "figure.dpi": 150,                              # 只影响屏幕预览
        "figure.constrained_layout.use": True,
        "figure.constrained_layout.w_pad": 0.02,        # 画布边缘留白，in
        "figure.constrained_layout.h_pad": 0.02,
        "figure.constrained_layout.wspace": 0.03,       # 子图间距，占子图宽度的比例
        "figure.constrained_layout.hspace": 0.03,
        # ---- 导出：不裁切、白底；600 dpi 用于栅格化元素和 imshow 重采样 ----
        "savefig.dpi": 600,
        "savefig.bbox": "standard",                     # 不用 "tight"，保证多图宽度一致
        "savefig.pad_inches": 0.0,
        "savefig.facecolor": "white",
        "savefig.transparent": False,
        "image.interpolation": "nearest",               # 传感器原图不做平滑插值
    })


def style(i):
    """第 i 条数据序列的 plot 关键字参数（颜色 + 线型 + 标记 + 实心/空心）。"""
    s = SERIES[i % len(SERIES)]
    color = C[s["key"]]
    return dict(color=color, linestyle=s["ls"], marker=s["marker"],
                markerfacecolor=color if s["filled"] else "white",
                markeredgecolor=color)


def panel_letter(ax, letter, dx=-24.0, dy=5.0):
    """在 Axes 左上角外侧放加粗的面板字母。dx、dy 为相对左上角的偏移，单位 pt。"""
    trans = offset_copy(ax.transAxes, fig=ax.figure, x=dx, y=dy, units="points")
    return ax.text(0, 1, letter, transform=trans, ha="left", va="bottom",
                   fontsize=FS["panel"], fontweight="bold")


def better(ax, direction="higher", loc="upper left", axis="y"):
    """在面板角上放一个正立的方向提示，例如 "↓ lower is better"。

    不要把 ↑/↓ 写进旋转 90° 的 y 轴标签：箭头会跟着文字一起转，方向就错了。
    """
    arrow = {("y", "higher"): "↑", ("y", "lower"): "↓",
             ("x", "higher"): "→", ("x", "lower"): "←"}[(axis, direction)]
    v, h = loc.split()
    return ax.text(0.03 if h == "left" else 0.97, 0.97 if v == "upper" else 0.03,
                   f"{arrow} {direction} is better", transform=ax.transAxes,
                   ha=h, va="top" if v == "upper" else "bottom",
                   fontsize=FS["annot"], color=TEXT["gray_mid"],
                   bbox=dict(facecolor="white", edgecolor="none", pad=1.0))


def fixed_axes(fig, left=0.50, right=0.08, bottom=0.40, top=0.26):
    """按固定英寸边距放一个 Axes，替代 constrained_layout。

    用于"多张同宽的图，数据区必须左右对齐、宽度完全一样"的场合：
    constrained_layout 会随标签长短改变数据区大小，固定边距不会。
    """
    fig.set_layout_engine("none")
    w, h = fig.get_size_inches()
    return fig.add_axes([left / w, bottom / h,
                         1 - (left + right) / w, 1 - (bottom + top) / h])


def label_line_end(ax, line, text=None, key=None, dx=3.0, dy=0.0, **kw):
    """在曲线末端直接标注名称（替代图例）。dx、dy 为偏移量，单位 pt。

    key: 色彩系统里的名字（"ours" / "base" ...），给了就用加深的文字色。
    """
    x, y = line.get_xdata()[-1], line.get_ydata()[-1]
    kw.setdefault("fontsize", FS["annot"])
    kw.setdefault("color", TEXT.get(key, line.get_color()))
    return ax.annotate(text or line.get_label(), xy=(x, y), xytext=(dx, dy),
                       textcoords="offset points", ha="left", va="center",
                       annotation_clip=False, **kw)


def save(fig, path, strict=False, min_pt=None, **kw):
    """先体检（文字越界 / 重叠 / 字号过小 / 缺字），再按画布原尺寸导出。

    strict=True 时发现问题直接报错，适合批量出图脚本。
    """
    from figcheck import audit_figure
    problems = audit_figure(fig, min_pt=MIN_FS if min_pt is None else min_pt)
    for p in problems:
        print(f"[figcheck] {path}: {p}")
    if problems and strict:
        raise RuntimeError(f"{path}: {len(problems)} 个版面问题，未导出")
    fig.savefig(path, **kw)
    return problems
