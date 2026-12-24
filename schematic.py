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
from matplotlib.patches import BoxStyle, Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

import style_setup as S

# 容器和方框的浅底色：对应色与白色按 15% : 85% 混合
TINT = {"ours": "#D9E3EE", "base": "#F9E7D9", "third": "#D9F0EE",
        "accent": "#FAF2E0", "gray": "#F2F2F2", "white": "#FFFFFF"}

# 方框的五种角色。全图只有 "new" 是高饱和的：它是本文新增或替换的模块
ROLES = {
    "plain": dict(fc="#FFFFFF", ec=S.C["gray_dark"], tc=S.C["ink"], ls="-"),
    "new": dict(fc=S.C["ours"], ec=S.C["ours"], tc="#FFFFFF", ls="-"),
    "soft": dict(fc=TINT["ours"], ec=S.C["ours"], tc=S.C["ink"], ls="-"),
    "data": dict(fc=TINT["gray"], ec=S.C["gray_mid"], tc=S.C["ink"], ls="-"),
    "ghost": dict(fc="#FFFFFF", ec=S.C["gray_mid"], tc=S.TEXT["gray_mid"], ls=(0, (3, 2))),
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
