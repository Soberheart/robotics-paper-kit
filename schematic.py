"""schematic.py —— 非数据图（头图、框图、关键帧条带）的积木

所有积木都画在"英寸画布"上：canvas(fig) 返回一个铺满整张图的 Axes，坐标单位就是英寸。
方框高 0.34 就是印刷出来的 0.34 in，字号和线宽不会因为缩放走样。

    import matplotlib.pyplot as plt
    import style_setup as S
    import schematic as D

    S.use(columnwidth_pt=252.0, textwidth_pt=516.0)
    fig = plt.figure(figsize=S.figsize("text", 2.3))
    ax = D.canvas(fig)
    a = D.box(ax, 0.2, 1.0, 0.9, 0.34, "Vision encoder")
    b = D.box(ax, 1.8, 1.0, 0.9, 0.34, "Force encoder", role="new")
    D.arrow(ax, a["r"], b["l"], "tokens")
    S.save(fig, "pipeline.pdf")
"""
from __future__ import annotations

import numpy as np
from matplotlib.collections import LineCollection
from matplotlib.path import Path
from matplotlib.patches import (
    BoxStyle, Circle, FancyArrowPatch, FancyBboxPatch, PathPatch, Polygon, Rectangle,
)

import style_setup as S

# 容器和方框的浅底色：对应色与白色按 15% : 85% 混合，外加暖米灰 Bento 与三层莫兰迪语义底色
TINT = {
    "ours": "#D9E3EE", "base": "#F9E7D9", "third": "#D9F0EE",
    "accent": "#FAF2E0", "gray": "#F2F2F2", "card": "#F6F7F9", "white": "#FFFFFF",
    "oatmeal": S.OATMEAL_BENTO["card_fc"],
    "oatmeal_inset": S.OATMEAL_BENTO["inset_fc"],
    "oatmeal_dock": S.OATMEAL_BENTO["dock_fc"],
    "agent": S.MORANDI_TIERS["agent"]["bg"],
    "bridge": S.MORANDI_TIERS["bridge"]["bg"],
    "robot": S.MORANDI_TIERS["robot"]["bg"],
}

# 方框的角色样式：支持经典单主色框图、暖米灰大模型模块与三层莫兰迪语义模块
ROLES = {
    "plain": dict(fc="#FFFFFF", ec=S.C["gray_dark"], tc=S.C["ink"], ls="-"),
    "new": dict(fc=S.C["ours"], ec=S.C["ours"], tc="#FFFFFF", ls="-"),
    "soft": dict(fc=TINT["ours"], ec=S.C["ours"], tc=S.C["ink"], ls="-"),
    "data": dict(fc=TINT["gray"], ec=S.C["gray_mid"], tc=S.C["ink"], ls="-"),
    "ghost": dict(fc="#FFFFFF", ec=S.C["gray_mid"], tc=S.TEXT["gray_mid"], ls=(0, (3, 2))),
    "lilac": dict(fc=S.OATMEAL_BENTO["backbone_fc"], ec=S.OATMEAL_BENTO["backbone_ec"],
                  tc="#352540", ls="-"),
    "amber": dict(fc=S.OATMEAL_BENTO["expert_fc"], ec=S.OATMEAL_BENTO["expert_ec"],
                  tc="#4E3405", ls="-"),
    "world": dict(fc=S.OATMEAL_BENTO["world_fc"], ec=S.OATMEAL_BENTO["world_fc"],
                  tc="#FFFFFF", ls="-"),
    "slate": dict(fc=S.OATMEAL_BENTO["slate_fc"], ec=S.OATMEAL_BENTO["slate_ec"],
                  tc="#243B4A", ls="-"),
    "oatmeal_inset": dict(fc=S.OATMEAL_BENTO["inset_fc"], ec=S.OATMEAL_BENTO["card_ec"],
                          tc=S.C["ink"], ls="-"),
    "agent": dict(fc=S.MORANDI_TIERS["agent"]["fc"], ec=S.MORANDI_TIERS["agent"]["ec"],
                  tc=S.C["ink"], ls="-"),
    "bridge": dict(fc=S.MORANDI_TIERS["bridge"]["fc"], ec=S.MORANDI_TIERS["bridge"]["ec"],
                   tc=S.C["ink"], ls="-"),
    "robot": dict(fc=S.MORANDI_TIERS["robot"]["fc"], ec=S.MORANDI_TIERS["robot"]["ec"],
                  tc=S.C["ink"], ls="-"),
}


def canvas(fig):
    """铺满整张图、以英寸为单位的 Axes，原点在左下角。"""
    fig.set_layout_engine("none")
    w, h = fig.get_size_inches()
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax


def plot_axes(fig, x, y, w, h):
    """在英寸坐标 (x, y, w, h) 处放一个普通的数据 Axes，用来在示意图里嵌曲线。"""
    fw, fh = fig.get_size_inches()
    return fig.add_axes([x / fw, y / fh, w / fw, h / fh])


def _anchors(x, y, w, h):
    return {"l": (x, y + h / 2), "r": (x + w, y + h / 2), "t": (x + w / 2, y + h),
            "b": (x + w / 2, y), "c": (x + w / 2, y + h / 2), "xywh": (x, y, w, h)}


def box(ax, x, y, w, h, text="", role="plain", lw=0.8, radius=0.05, fontsize=None,
        weight="regular", zorder=3):
    """圆角方框。(x, y) 是左下角，单位 in。返回四边中点等锚点，供 arrow() 连线。"""
    r = ROLES[role]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=BoxStyle("Round", pad=0, rounding_size=radius),
                                fc=r["fc"], ec=r["ec"], lw=lw, ls=r["ls"], zorder=zorder))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", color=r["tc"],
                fontsize=fontsize or S.FS["annot"], fontweight=weight, linespacing=1.15,
                zorder=zorder + 1)
    return _anchors(x, y, w, h)


def container(ax, x, y, w, h, title=None, tint="gray", radius=0.08, zorder=0):
    """带浅底色的分组容器，标题在左上角内侧。只用底色分组，不画边线。"""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=BoxStyle("Round", pad=0, rounding_size=radius),
                                fc=TINT[tint], ec="none", zorder=zorder))
    if title:
        ax.text(x + 0.08, y + h - 0.07, title, ha="left", va="top", fontsize=S.FS["annot"],
                fontweight="bold", color=S.C["ink"], zorder=zorder + 1)
    return _anchors(x, y, w, h)


def arrow(ax, p0, p1, text=None, color=None, lw=0.9, ls="-", head=6.0, rad=0.0,
          text_dy=0.07, text_kw=None, zorder=2):
    """从 p0 到 p1 的箭头。rad 非 0 时走弧线。text 写在中点上方 text_dy 英寸处。"""
    color = color or S.C["gray_dark"]
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=head, lw=lw, ls=ls,
                                 color=color, shrinkA=0, shrinkB=0,
                                 connectionstyle=f"arc3,rad={rad}", zorder=zorder))
    if text:
        kw = dict(ha="center", va="bottom", fontsize=S.FS["annot"], color=S.C["ink"])
        kw.update(text_kw or {})
        ax.text((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + text_dy, text, zorder=zorder + 2, **kw)


def route(ax, points, text=None, text_at=None, color=None, lw=0.9, ls="-", head=6.0, zorder=2):
    """沿折线 points 走的箭头（直角连线、反馈回路）。箭头在最后一个点。

    text_at 是文字的 (x, y)；文字带白底，可以直接压在线上。
    """
    color = color or S.C["gray_dark"]
    pts = np.asarray(points, dtype=float)
    ax.plot(pts[:-1, 0], pts[:-1, 1], color=color, lw=lw, ls=ls, solid_capstyle="butt",
            solid_joinstyle="miter", zorder=zorder)
    ax.add_patch(FancyArrowPatch(tuple(pts[-2]), tuple(pts[-1]), arrowstyle="-|>", mutation_scale=head,
                                 lw=lw, ls=ls, color=color, shrinkA=0, shrinkB=0, zorder=zorder))
    if text:
        ax.text(*text_at, text, ha="center", va="center", fontsize=S.FS["annot"], color=color,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=zorder + 2)


def pills(ax, x, y, n=3, color=None, w=0.13, h=0.07, gap=0.035, filled=True, zorder=4):
    """一排表示 token 或特征的小药丸，从 x 起向右排，纵向以 y 为中心。返回总宽度。"""
    color = color or S.C["gray_mid"]
    for i in range(n):
        ax.add_patch(FancyBboxPatch((x + i * (w + gap), y - h / 2), w, h,
                                    boxstyle=BoxStyle("Round", pad=0, rounding_size=h / 2),
                                    fc=color if filled else "#FFFFFF", ec=color, lw=0.7, zorder=zorder))
    return n * w + (n - 1) * gap


def badge(ax, x, y, label, color=None, radius=0.08, zorder=6):
    """编号圆标 ①②③：图里放编号，图注里按编号解释。"""
    color = color or S.C["ink"]
    ax.add_patch(Circle((x, y), radius, fc="#FFFFFF", ec=color, lw=0.7, zorder=zorder))
    ax.text(x, y, str(label), ha="center", va="center_baseline", fontsize=S.FS["annot"],
            color=color, zorder=zorder + 1)


def image_slot(ax, x, y, w, h, image=None, caption=None, tag=None, time=None,
               border=None, border_lw=1.5, placeholder="photo", zorder=3):
    """图像位：给了 image（数组）就居中裁切后显示，没给就画灰色占位。

    caption 底部说明条（半透明白底）   tag 左上角标签，如 "Real" / "Sim" / "A"
    time    右上角时间戳，如 "1.6 s"    border 高亮边框颜色，如 S.C["accent"]
    """
    if image is not None:
        img = np.asarray(image)
        ih, iw = img.shape[:2]
        if iw / ih > w / h:                       # 图更宽：左右裁掉
            keep = int(round(ih * w / h))
            img = img[:, (iw - keep) // 2:(iw - keep) // 2 + keep]
        else:                                     # 图更高：上下裁掉
            keep = int(round(iw * h / w))
            img = img[(ih - keep) // 2:(ih - keep) // 2 + keep]
        ax.imshow(img, extent=(x, x + w, y, y + h), zorder=zorder, aspect="auto")
    else:
        ax.add_patch(Rectangle((x, y), w, h, fc="#E9E9E9", ec="none", zorder=zorder))
        ax.plot([x, x + w], [y, y + h], color="#D6D6D6", lw=0.5, zorder=zorder)
        ax.plot([x, x + w], [y + h, y], color="#D6D6D6", lw=0.5, zorder=zorder)
        if placeholder:
            ax.text(x + w / 2, y + h / 2 + (0.06 if caption else 0), placeholder, ha="center",
                    va="center", fontsize=S.FS["annot"], color=S.TEXT["gray_mid"], zorder=zorder + 1,
                    bbox=dict(facecolor="#E9E9E9", edgecolor="none", pad=1.5))
    if caption:
        band = 0.17
        ax.add_patch(Rectangle((x, y), w, band, fc="#FFFFFF", ec="none", alpha=0.85, zorder=zorder + 2))
        ax.text(x + w / 2, y + band / 2, caption, ha="center", va="center", fontsize=S.FS["annot"],
                color=S.C["ink"], zorder=zorder + 3)
    small = dict(fontsize=6.5, color="#FFFFFF", zorder=zorder + 3,
                 bbox=dict(facecolor=S.C["ink"], edgecolor="none", alpha=0.8, pad=1.5))
    if tag:
        ax.text(x + 0.04, y + h - 0.04, tag, ha="left", va="top", **small)
    if time:
        ax.text(x + w - 0.04, y + h - 0.04, time, ha="right", va="top", **small)
    ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=border or S.C["gray_light"],
                           lw=border_lw if border else 0.5, zorder=zorder + 4))
    return _anchors(x, y, w, h)


def callout(ax, x, y, w, h, color=None, lw=1.5, zorder=8):
    """在图像上圈出关键区域的方框。同一组对比图里，各图圈同一个位置。"""
    ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=color or S.C["accent"], lw=lw, zorder=zorder))
    return _anchors(x, y, w, h)


def bento_card(ax, x, y, w, h, title=None, step=None, accent_bar=False,
               tint="card", ec="#DFE3E8", lw=0.6, radius=0.07, note=None, zorder=0):
    """2026 Bento 浅底细边卡片。支持编号徽章 step（如 "01"）或左侧主色竖杠 accent_bar。"""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=BoxStyle("Round", pad=0, rounding_size=radius),
                                fc=TINT[tint], ec=ec, lw=lw, zorder=zorder))
    tx = x + 0.08
    ty = y + h - 0.125
    if step:
        sw, sh = 0.22, 0.15
        ax.add_patch(FancyBboxPatch((x + 0.07, ty - sh / 2), sw, sh,
                                    boxstyle=BoxStyle("Round", pad=0, rounding_size=0.04),
                                    fc=S.C["ours"], ec="none", zorder=zorder + 1))
        ax.text(x + 0.07 + sw / 2, ty, str(step), ha="center", va="center",
                fontsize=S.FS["annot"], fontweight="bold", color="#FFFFFF", zorder=zorder + 2)
        tx = x + 0.07 + sw + 0.06
    elif accent_bar:
        ax.add_patch(FancyBboxPatch((x + 0.07, ty - 0.065), 0.032, 0.13,
                                    boxstyle=BoxStyle("Round", pad=0, rounding_size=0.014),
                                    fc=S.C["ours"], ec="none", zorder=zorder + 1))
        tx = x + 0.14
    if title:
        ax.text(tx, ty, title, ha="left", va="center", fontsize=S.FS["annot"],
                fontweight="bold", color=S.C["ink"], zorder=zorder + 2)
    if note:
        ax.text(x + w - 0.08, ty, note, ha="right", va="center", fontsize=6.5,
                color=S.TEXT["gray_mid"], zorder=zorder + 2)
    return _anchors(x, y, w, h)


def pill_tag(ax, x, y, text, role="ours", w=None, h=0.17, fontsize=None, weight="bold", zorder=5):
    """圆角胶囊徽章（用于 KPI、倍率增益、状态标签或 API 药丸），纵向以 y 为中心。"""
    styles = {
        "ours": dict(fc=S.C["ours"], ec="none", tc="#FFFFFF"),
        "ink": dict(fc=S.C["ink"], ec="none", tc="#FFFFFF"),
        "soft": dict(fc=TINT["ours"], ec=S.C["ours"], tc=S.TEXT["ours"]),
        "code": dict(fc="#FFFFFF", ec=S.C["gray_light"], tc=S.C["ink"]),
        "muted": dict(fc="#EAECEF", ec="none", tc=S.C["gray_dark"]),
    }
    st = styles[role]
    fs = fontsize or S.FS["annot"]
    if w is None:
        w = max(0.32, 0.056 * len(text) * (fs / 7.0) + 0.14)
    ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=h / 2),
                                fc=st["fc"], ec=st["ec"], lw=0.6, zorder=zorder))
    ax.text(x + w / 2, y, text, ha="center", va="center", fontsize=fs,
            fontweight=weight, color=st["tc"],
            family="monospace" if role == "code" else None, zorder=zorder + 1)
    return _anchors(x, y - h / 2, w, h)


def stage_chevrons(ax, x, y, w, h, labels, active=1, gap=0.03, tip=0.08, zorder=4):
    """横向互锁燕尾阶段条（如 Pre-train > Consolidate > Post-train），active 项用主色高亮。"""
    n = len(labels)
    seg_w = (w - gap * (n - 1)) / n
    anchors = []
    for i, label in enumerate(labels):
        x0 = x + i * (seg_w + gap)
        x1 = x0 + seg_w
        if i == 0:
            pts = [(x0, y), (x1 - tip, y), (x1, y + h / 2), (x1 - tip, y + h), (x0, y + h)]
            cx = x0 + (seg_w - tip * 0.4) / 2
        else:
            pts = [(x0, y), (x1 - tip, y), (x1, y + h / 2), (x1 - tip, y + h),
                   (x0, y + h), (x0 + tip, y + h / 2)]
            cx = x0 + (seg_w + tip * 0.2) / 2
        is_act = (i == active)
        fc = S.C["ours"] if is_act else "#4A4E54"
        ax.add_patch(Polygon(pts, closed=True, fc=fc, ec="none", zorder=zorder))
        ax.text(cx, y + h / 2, label, ha="center", va="center", fontsize=S.FS["annot"],
                fontweight="bold" if is_act else "regular", color="#FFFFFF", zorder=zorder + 1)
        anchors.append(_anchors(x0, y, seg_w, h))
    return anchors


def dock_strip(ax, x, y, w, h, tags, title=None, note=None, pad_x=0.07, gap=0.05, zorder=1):
    """多本体 / 多任务缩略图坞站条带（顶栏或底栏），等宽排列多个紧凑图像位。"""
    bento_card(ax, x, y, w, h, title=title, note=note, tint="card", zorder=zorder)
    top_reserve = 0.23 if title else 0.06
    iy = y + 0.06
    ih = h - top_reserve - 0.06
    n = len(tags)
    iw = (w - 2 * pad_x - gap * (n - 1)) / n
    slots = []
    for i, t in enumerate(tags):
        ix = x + pad_x + i * (iw + gap)
        slots.append(image_slot(ax, ix, iy, iw, ih, tag=t, placeholder="", zorder=zorder + 2))
    return slots


def train_badge(ax, x, y, mode="train", label=None, size=0.12, pill=None,
                fontsize=6.2, zorder=6):
    """纯矢量可训练火焰 / 冻结雪花状态标（不依赖系统 Emoji 字体，杜绝缺字方框与 Type 3）。

    mode : "train"（珊瑚橙双层火焰）| "frozen"（冷灰蓝六枝雪花）
    label: 可选短标签（如 "Train" / "Frozen"）；传字符串时自动画圆角胶囊底板
    (x, y): 图标中心（无 label 时）或胶囊左缘中点（有 label 时），单位 in
    """
    is_train = (mode == "train")
    if pill is None:
        pill = label is not None
    fg = "#DF5A43" if is_train else S.OATMEAL_BENTO["slate_ec"]
    bg = "#FDF1EE" if is_train else "#EEF4F8"

    if pill:
        txt = label or ("Train" if is_train else "Frozen")
        h = max(size * 1.28, 0.155)
        pad_l = h * 0.52
        w = pad_l + 0.04 + (0.052 * len(txt) * (fontsize / 6.5) + 0.07 if txt else pad_l)
        ax.add_patch(FancyBboxPatch((x, y - h / 2), w, h,
                                    boxstyle=BoxStyle("Round", pad=0, rounding_size=h / 2),
                                    fc=bg, ec=fg, lw=0.55, zorder=zorder))
        icx = x + pad_l
        if txt:
            ax.text(x + pad_l + 0.055, y, txt, ha="left", va="center",
                    fontsize=fontsize, fontweight="bold", color=fg, zorder=zorder + 2)
        box_anchor = _anchors(x, y - h / 2, w, h)
    else:
        icx = x
        r_bg = size * 0.62
        ax.add_patch(Circle((icx, y), r_bg, fc=bg, ec=fg, lw=0.45, alpha=0.95, zorder=zorder))
        box_anchor = _anchors(icx - r_bg, y - r_bg, 2 * r_bg, 2 * r_bg)

    r = size * 0.46
    if is_train:
        # 双层矢量火焰（外焰珊瑚红 + 内焰暖金）
        outer = [
            (icx, y - r * 0.92),
            (icx + r * 0.78, y - r * 0.88),
            (icx + r * 0.92, y - r * 0.12),
            (icx + r * 0.42, y + r * 0.50),
            (icx + r * 0.14, y + r * 1.02),
            (icx - r * 0.22, y + r * 0.52),
            (icx - r * 0.12, y + r * 0.18),
            (icx - r * 0.50, y + r * 0.46),
            (icx - r * 0.86, y - r * 0.18),
            (icx - r * 0.72, y - r * 0.88),
            (icx, y - r * 0.92),
        ]
        codes = [
            Path.MOVETO,
            Path.CURVE4, Path.CURVE4, Path.CURVE4,
            Path.LINETO,
            Path.LINETO, Path.LINETO,
            Path.LINETO,
            Path.CURVE4, Path.CURVE4, Path.CURVE4,
        ]
        ax.add_patch(PathPatch(Path(outer, codes), fc=fg, ec="none", zorder=zorder + 1))
        ri = r * 0.48
        inner = [
            (icx + ri * 0.05, y - r * 0.82),
            (icx + ri * 0.80, y - r * 0.75),
            (icx + ri * 0.72, y - r * 0.10),
            (icx + ri * 0.08, y + ri * 0.52),
            (icx - ri * 0.62, y - r * 0.12),
            (icx - ri * 0.68, y - r * 0.75),
            (icx + ri * 0.05, y - r * 0.82),
        ]
        icodes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4,
                  Path.CURVE4, Path.CURVE4, Path.CURVE4]
        ax.add_patch(PathPatch(Path(inner, icodes), fc="#F8C957", ec="none", zorder=zorder + 2))
    else:
        # 六枝矢量雪花（主轴 + 分叉短翼）
        for deg in (0, 60, 120):
            th = np.deg2rad(deg)
            dx, dy = r * 0.94 * np.cos(th), r * 0.94 * np.sin(th)
            ax.plot([icx - dx, icx + dx], [y - dy, y + dy],
                    color=fg, lw=0.75, solid_capstyle="round", zorder=zorder + 1)
        for deg in range(0, 360, 60):
            th = np.deg2rad(deg)
            bx, by = icx + r * 0.50 * np.cos(th), y + r * 0.50 * np.sin(th)
            for side in (-34, 34):
                bth = np.deg2rad(deg + side)
                tx, ty = bx + r * 0.36 * np.cos(bth), by + r * 0.36 * np.sin(bth)
                ax.plot([bx, tx], [by, ty], color=fg, lw=0.58,
                        solid_capstyle="round", zorder=zorder + 1)
        ax.add_patch(Circle((icx, y), r * 0.16, fc="#FFFFFF", ec=fg, lw=0.5, zorder=zorder + 2))
    return box_anchor


def _rounded_top_bar(ax, x, y, w, h, radius=0.022, fc="#3F7062", ec="none", lw=0.0, zorder=4):
    """底边直角、顶边圆角的等比例矢量柱体（画在英寸画布上，圆角绝不拉伸变形）。"""
    if h <= 1e-4:
        return
    r = min(radius, w * 0.48, h * 0.85)
    k = 0.55228475 * r
    verts = [
        (x, y),
        (x, y + h - r),
        (x, y + h - r + k), (x + r - k, y + h), (x + r, y + h),
        (x + w - r, y + h),
        (x + w - r + k, y + h), (x + w, y + h - r + k), (x + w, y + h - r),
        (x + w, y),
        (x, y),
    ]
    codes = [
        Path.MOVETO,
        Path.LINETO,
        Path.CURVE4, Path.CURVE4, Path.CURVE4,
        Path.LINETO,
        Path.CURVE4, Path.CURVE4, Path.CURVE4,
        Path.LINETO,
        Path.CLOSEPOLY,
    ]
    ax.add_patch(PathPatch(Path(verts, codes), fc=fc, ec=ec, lw=lw, zorder=zorder))


def rounded_bar_card(ax, x, y, w, h, groups, values, series=None, colors=None,
                     yticks=(0, 45, 90), ylim=None, title=None, tag=None,
                     inset_fc=None, inset_ec="none", bar_radius=0.022,
                     show_legend=True, legend_ncol=None, fontsize=6.2, zorder=2):
    """无轴框圆顶微柱评测卡（暖米灰 Bento 核心定量积木）。

    groups : 组标签列表，如 ["SR ↑", "Partial ↑"]
    values : 形状为 (len(groups), len(series)) 的二维数值序列
    series : 方法名称列表（用于底部图例），如 ["π0", "SFT", "Ours"]
    yticks : 3 个干净的 Y 轴刻度（默认从 0 起），按精确线性比例映射到英寸画布
    tag    : 右上角基准或本体角标，如 "SimplerEnv" / "Dual-Arm"
    """
    vals = np.asarray(values, dtype=float)
    if vals.ndim == 1:
        vals = vals[:, None]
    n_grp, n_ser = vals.shape
    if colors is None:
        palette = [
            S.OATMEAL_BENTO["backbone_ec"],
            S.OATMEAL_BENTO["world_mid"],
            S.OATMEAL_BENTO["world_fc"],
            S.OATMEAL_BENTO["coral"],
        ]
        colors = [palette[i % len(palette)] for i in range(n_ser)]

    fc = inset_fc if inset_fc is not None else S.OATMEAL_BENTO["inset_fc"]
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.05),
                                fc=fc, ec=inset_ec, lw=0.5, zorder=zorder))

    top_pad = 0.16 if (title or tag) else 0.08
    if title:
        ax.text(x + 0.06, y + h - 0.045, title, ha="left", va="top",
                fontsize=fontsize, fontweight="bold", color=S.C["ink"], zorder=zorder + 2)
    if tag:
        ax.text(x + w - 0.06, y + h - 0.045, tag, ha="right", va="top",
                fontsize=fontsize, color=S.TEXT["gray_mid"], zorder=zorder + 2)

    leg_h = 0.15 if (show_legend and series) else 0.0
    xlab_h = 0.13
    px0 = x + 0.25
    px1 = x + w - 0.06
    py0 = y + 0.04 + leg_h + xlab_h
    py1 = y + h - top_pad - 0.03

    y_min = float(yticks[0]) if ylim is None else float(ylim[0])
    y_max = float(max(yticks[-1], np.max(vals) * 1.05)) if ylim is None else float(ylim[1])
    span = max(y_max - y_min, 1e-6)

    def _ymap(v):
        return py0 + (np.clip(v, y_min, y_max) - y_min) / span * (py1 - py0)

    # 3 条干净水平参考细线与左刻度
    for yt in yticks:
        yy = _ymap(yt)
        ax.plot([px0, px1], [yy, yy], color="#E2DDD2", lw=0.45, zorder=zorder + 1)
        lbl = f"{int(yt)}" if abs(yt - round(yt)) < 1e-6 else f"{yt:g}"
        ax.text(px0 - 0.035, yy, lbl, ha="right", va="center",
                fontsize=fontsize, color=S.C["gray_dark"], zorder=zorder + 2)
    ax.plot([px0, px1], [py0, py0], color="#C8C2B4", lw=0.55, zorder=zorder + 3)

    # 分组圆顶柱体
    plot_w = px1 - px0
    grp_slot = plot_w / n_grp
    clus_w = min(grp_slot * 0.72, n_ser * 0.15)
    bar_gap = 0.014 if n_ser <= 3 else 0.010
    bw = (clus_w - bar_gap * (n_ser - 1)) / n_ser

    for g in range(n_grp):
        gx_center = px0 + (g + 0.5) * grp_slot
        x_start = gx_center - clus_w / 2
        for s_idx in range(n_ser):
            bx = x_start + s_idx * (bw + bar_gap)
            bh = max(0.0, _ymap(vals[g, s_idx]) - py0)
            _rounded_top_bar(ax, bx, py0, bw, bh, radius=bar_radius,
                             fc=colors[s_idx], zorder=zorder + 2)
        ax.text(gx_center, py0 - 0.035, groups[g], ha="center", va="top",
                fontsize=fontsize, color=S.C["ink"], zorder=zorder + 2)

    # 底部紧凑色块图例
    if show_legend and series:
        ncol = legend_ncol or len(series)
        nrows = int(np.ceil(len(series) / ncol))
        ly_top = y + 0.035 + (nrows - 1) * 0.105
        col_w = (w - 0.10) / ncol
        sw = 0.065
        for idx, name in enumerate(series):
            r_i, c_i = divmod(idx, ncol)
            lx = x + 0.06 + c_i * col_w
            ly = ly_top - r_i * 0.105 + 0.03
            ax.add_patch(FancyBboxPatch((lx, ly - sw / 2), sw, sw,
                                        boxstyle=BoxStyle("Round", pad=0, rounding_size=0.015),
                                        fc=colors[idx], ec="none", zorder=zorder + 2))
            ax.text(lx + sw + 0.028, ly, name, ha="left", va="center",
                    fontsize=fontsize, color=S.C["ink"], zorder=zorder + 2)

    return _anchors(x, y, w, h)


def tier_legend(ax, x, y, w, h, tiers=None, phases=None, radius=0.06,
                fontsize=6.2, zorder=3):
    """右下角显式三层莫兰迪语义色图例 + 彩色编号阶段箭头图例（① → ④）。"""
    tiers = tiers or [
        ("agent", S.MORANDI_TIERS["agent"]["label"]),
        ("bridge", S.MORANDI_TIERS["bridge"]["label"]),
        ("robot", S.MORANDI_TIERS["robot"]["label"]),
    ]
    phases = phases if phases is not None else S.MORANDI_PHASES

    if phases:
        gap = 0.05
        tier_h = max(0.38, h * 0.40)
        phase_h = h - tier_h - gap
        # 上框：四阶段彩色编号箭头
        py = y + tier_h + gap
        ax.add_patch(FancyBboxPatch((x, py), w, phase_h,
                                    boxstyle=BoxStyle("Round", pad=0, rounding_size=radius),
                                    fc="#FAFBFD", ec="#D5DCE4", lw=0.6, zorder=zorder))
        n_p = len(phases)
        step_y = (phase_h - 0.08) / max(n_p, 1)
        for i, ph in enumerate(phases):
            cy = py + phase_h - 0.04 - (i + 0.5) * step_y
            col = ph["color"]
            r_c = min(0.058, step_y * 0.40)
            cx = x + 0.11
            ax.add_patch(Circle((cx, cy), r_c, fc="#FFFFFF", ec=col, lw=0.75, zorder=zorder + 1))
            ax.text(cx, cy, str(ph["num"]), ha="center", va="center_baseline",
                    fontsize=fontsize, fontweight="bold", color=col, zorder=zorder + 2)
            ax.add_patch(FancyArrowPatch((cx + r_c + 0.025, cy), (cx + r_c + 0.20, cy),
                                         arrowstyle="-|>", mutation_scale=5.0, lw=0.95,
                                         color=col, shrinkA=0, shrinkB=0, zorder=zorder + 1))
            ax.text(cx + r_c + 0.24, cy, ph["label"], ha="left", va="center",
                    fontsize=fontsize, fontweight="bold", color=S.C["ink"], zorder=zorder + 2)
        ty, th = y, tier_h
    else:
        ty, th = y, h

    # 下框：三层莫兰迪语义色块图例
    ax.add_patch(FancyBboxPatch((x, ty), w, th,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=radius),
                                fc="#FAFBFD", ec="#D5DCE4", lw=0.6, zorder=zorder))
    n_t = len(tiers)
    step_t = (th - 0.06) / max(n_t, 1)
    for i, item in enumerate(tiers):
        key, lbl = item if isinstance(item, tuple) else (item, S.MORANDI_TIERS[item]["label"])
        spec = S.MORANDI_TIERS[key]
        cy = ty + th - 0.03 - (i + 0.5) * step_t
        sw, sh = 0.24, min(0.085, step_t * 0.68)
        ax.add_patch(FancyBboxPatch((x + 0.07, cy - sh / 2), sw, sh,
                                    boxstyle=BoxStyle("Round", pad=0, rounding_size=0.02),
                                    fc=spec["fc"], ec=spec["ec"], lw=0.7, zorder=zorder + 1))
        ax.text(x + 0.07 + sw + 0.07, cy, lbl, ha="left", va="center",
                fontsize=fontsize, fontweight="bold", color=S.C["ink"], zorder=zorder + 2)
    return _anchors(x, y, w, h)


def _synthetic_workspace_scene(w_in, h_in, ppi=320):
    """生成高分辨率（>=300 PPI）合成真机桌面背景，供未传入实拍照片时展示轨迹叠加。"""
    pw = max(120, int(np.ceil(w_in * ppi)))
    ph = max(100, int(np.ceil(h_in * ppi)))
    uu, vv = np.meshgrid(np.linspace(0, 1, pw), np.linspace(0, 1, ph))

    # 柔和工作室漫反射背景 + 桌面透视分割线
    wall = 0.79 - 0.10 * ((uu - 0.52) ** 2 + 0.7 * vv)
    img = np.stack([wall * 0.95, wall * 0.97, wall * 1.00], axis=-1)
    table = vv > 0.55
    t_grad = 0.70 - 0.12 * (vv - 0.55)
    img[table] = np.stack([t_grad, t_grad * 0.98, t_grad * 0.94], axis=-1)[table]
    horizon = np.abs(vv - 0.55) < 0.008
    img[horizon] *= 0.72

    # 机械臂立柱与连杆剪影
    arm_base = (np.abs(uu - 0.24) < 0.065) & (vv > 0.14) & (vv < 0.62)
    img[arm_base] *= 0.42
    d_link = np.abs((vv - 0.20) - 0.52 * (uu - 0.24))
    link_mask = (d_link < 0.042) & (uu >= 0.22) & (uu <= 0.66)
    img[link_mask] *= 0.48

    # 桌面目标碗与干扰物柔和色块
    for cx, cy, rx, ry, col in [
        (0.32, 0.74, 0.065, 0.075, (0.78, 0.36, 0.34)),
        (0.56, 0.76, 0.095, 0.050, (0.82, 0.72, 0.30)),
        (0.76, 0.74, 0.080, 0.085, (0.76, 0.32, 0.28)),
    ]:
        m = ((uu - cx) / rx) ** 2 + ((vv - cy) / ry) ** 2 < 1.0
        img[m] = 0.35 * img[m] + 0.65 * np.array(col)
    return np.clip(img, 0.0, 1.0)


def trajectory_overlay(ax, x, y, w, h, points, strokes_text="Strokes: 8",
                       scene=None, dim=0.35, end_kind="star",
                       start_offset=(0.0, 0.11), end_offset=(0.0, -0.11),
                       caption=None, border=None, fontsize=6.2, zorder=3):
    """压暗真机底图（35% dim）+ 紫→青→黄时间渐变轨迹 + START/END 标记 + 右上角定量胶囊。

    points: 归一化面板内坐标序列 [(u0, v0), ...]，u, v ∈ [0, 1]，原点在面板左下角
    end_kind: "star"（成功平滑到达，白底绿星）| "cross"（基线抖动失败，白底红叉）
    """
    base_img = _synthetic_workspace_scene(w, h) if scene is None else np.asarray(scene, dtype=float)
    if base_img.max() > 1.05:
        base_img = base_img / 255.0
    dimmed = np.clip(base_img[..., :3] * (1.0 - dim), 0.0, 1.0)
    ax.imshow(dimmed, extent=(x, x + w, y, y + h), zorder=zorder, aspect="auto")

    # 归一化轨迹点加密插值，映射为紫 → 青 → 黄时间渐变线段
    pts = np.asarray(points, dtype=float)
    px = x + pts[:, 0] * w
    py = y + pts[:, 1] * h
    diffs = np.hypot(np.diff(px), np.diff(py))
    cum = np.concatenate([[0.0], np.cumsum(diffs)])
    total = max(cum[-1], 1e-6)
    s_dense = np.linspace(0.0, total, 96)
    dx_dense = np.interp(s_dense, cum, px)
    dy_dense = np.interp(s_dense, cum, py)

    # 底层暗色描边衬托荧光渐变线
    ax.plot(dx_dense, dy_dense, color="#101418", lw=2.3, alpha=0.45,
            solid_capstyle="round", zorder=zorder + 1)

    t_norm = np.linspace(0.0, 1.0, len(s_dense) - 1)
    c_stops = np.array([
        [0.44, 0.16, 0.64],   # 起点：电光紫
        [0.13, 0.72, 0.74],   # 中段：荧光青
        [0.98, 0.91, 0.22],   # 终点：高亮柠檬黄
    ])
    seg_cols = np.column_stack([
        np.interp(t_norm, [0.0, 0.52, 1.0], c_stops[:, ch]) for ch in range(3)
    ])
    segs = np.stack([
        np.column_stack([dx_dense[:-1], dy_dense[:-1]]),
        np.column_stack([dx_dense[1:], dy_dense[1:]]),
    ], axis=1)
    lc = LineCollection(segs, colors=seg_cols, linewidths=1.55,
                        capstyle="round", joinstyle="round", zorder=zorder + 2)
    ax.add_artist(lc)

    # START 蓝圆 + 标签胶囊
    sx, sy = px[0], py[0]
    ax.add_patch(Circle((sx, sy), 0.042, fc="#1E88E5", ec="#FFFFFF", lw=1.0, zorder=zorder + 4))
    st_x = np.clip(sx + start_offset[0], x + 0.19, x + w - 0.19)
    st_y = np.clip(sy + start_offset[1], y + 0.09, y + h - 0.09)
    sw_p, sh_p = 0.34, 0.115
    ax.add_patch(FancyBboxPatch((st_x - sw_p / 2, st_y - sh_p / 2), sw_p, sh_p,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.025),
                                fc="#FFFFFF", ec="#1E88E5", lw=0.7, zorder=zorder + 4))
    ax.text(st_x, st_y, "START", ha="center", va="center",
            fontsize=6.0, fontweight="bold", color="#1565C0", zorder=zorder + 5)

    # END 标记（五角星或红叉）+ 标签胶囊
    ex, ey = px[-1], py[-1]
    if end_kind == "star":
        end_col = "#2E7D32"
        r_out, r_in = 0.056, 0.025
        angs = np.deg2rad(90 + np.arange(10) * 36)
        radii = np.where(np.arange(10) % 2 == 0, r_out, r_in)
        star_xy = np.column_stack([ex + radii * np.cos(angs), ey + radii * np.sin(angs)])
        ax.add_patch(Polygon(star_xy, closed=True, fc="#FFFFFF", ec=end_col,
                             lw=0.95, zorder=zorder + 4))
    else:
        end_col = "#C62828"
        d = 0.042
        ax.plot([ex - d, ex + d], [ey - d, ey + d], color="#FFFFFF", lw=2.5,
                solid_capstyle="round", zorder=zorder + 4)
        ax.plot([ex - d, ex + d], [ey + d, ey - d], color="#FFFFFF", lw=2.5,
                solid_capstyle="round", zorder=zorder + 4)
        ax.plot([ex - d, ex + d], [ey - d, ey + d], color=end_col, lw=1.4,
                solid_capstyle="round", zorder=zorder + 5)
        ax.plot([ex - d, ex + d], [ey + d, ey - d], color=end_col, lw=1.4,
                solid_capstyle="round", zorder=zorder + 5)

    en_x = np.clip(ex + end_offset[0], x + 0.16, x + w - 0.16)
    en_y = np.clip(ey + end_offset[1], y + 0.09, y + h - 0.09)
    ew_p, eh_p = 0.27, 0.115
    ax.add_patch(FancyBboxPatch((en_x - ew_p / 2, en_y - eh_p / 2), ew_p, eh_p,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.025),
                                fc="#FFFFFF", ec=end_col, lw=0.7, zorder=zorder + 4))
    ax.text(en_x, en_y, "END", ha="center", va="center",
            fontsize=6.0, fontweight="bold", color=end_col, zorder=zorder + 5)

    # 右上角黑底黄字高对比定量胶囊
    kw = max(0.56, 0.052 * len(strokes_text) + 0.13)
    kh = 0.155
    kx = x + w - kw - 0.055
    ky = y + h - kh - 0.055
    ax.add_patch(FancyBboxPatch((kx, ky), kw, kh,
                                boxstyle=BoxStyle("Round", pad=0, rounding_size=0.04),
                                fc="#161616", ec="#F2D03B", lw=0.85, zorder=zorder + 5))
    ax.text(kx + kw / 2, ky + kh / 2, strokes_text, ha="center", va="center",
            fontsize=fontsize, fontweight="bold", color="#FFE14D", zorder=zorder + 6)

    if caption:
        band = 0.165
        ax.add_patch(Rectangle((x, y), w, band, fc="#121417", ec="none",
                               alpha=0.78, zorder=zorder + 3))
        ax.text(x + w / 2, y + band / 2, caption, ha="center", va="center",
                fontsize=fontsize, color="#FFFFFF", zorder=zorder + 4)

    ax.add_patch(Rectangle((x, y), w, h, fc="none", ec=border or "#40444A",
                           lw=1.1 if border else 0.6, zorder=zorder + 6))
    return _anchors(x, y, w, h)
