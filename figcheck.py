"""figcheck.py —— 出图体检

audit_figure(fig)   导出前：文字是否超出画布、是否互相重叠、字号是否低于下限、是否缺字
audit_pdf(path)     导出后：页面宽度是否等于栏宽、是否含 Type 3 或未嵌入字体
image_ppi(path)     导出后：PDF 内每张位图的有效分辨率（需要 poppler 的 pdfimages）

命令行：python figcheck.py --widths 3.487,7.140 figs/*.pdf paper.pdf
        （--widths 填目标模板的栏宽和版心宽，单位 in；不填则不检查宽度；
          页面宽度 >= 8 in 的文件按整篇论文处理，只查字体和位图）
"""
from __future__ import annotations

import itertools
import shutil
import subprocess
import sys
import warnings


def audit_figure(fig, min_pt=7.0, tol_px=1.0):
    """返回问题列表，空列表表示通过。在所有元素画完之后、savefig 之前调用。"""
    if not hasattr(fig.canvas, "get_renderer"):     # 非 Agg 后端时换成 Agg 画布
        from matplotlib.backends.backend_agg import FigureCanvasAgg
        FigureCanvasAgg(fig)
    renderer = fig.canvas.get_renderer()
    drawn = []
    original = renderer.draw_text

    def spy(gc, x, y, s, prop, angle, ismath=False, mtext=None):
        if mtext is not None and mtext not in drawn:
            drawn.append(mtext)                 # 只记录真正画出来的文字
        return original(gc, x, y, s, prop, angle, ismath=ismath, mtext=mtext)

    renderer.draw_text = spy
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fig.draw(renderer)                  # 触发布局，constrained_layout 在这一步生效
    finally:
        del renderer.draw_text

    fb = fig.bbox                               # 画布边界，单位像素
    boxes, problems = [], []
    for w in caught:                            # 字体里没有的符号会被画成方框
        if "missing from" in str(w.message):
            problems.append("缺字：" + str(w.message).splitlines()[0])
    for t in drawn:
        s = " ".join(t.get_text().split())
        bb = t.get_window_extent(renderer)
        if not s or bb.width == 0 or bb.height == 0:
            continue
        boxes.append((s, bb, t))
        over = max(fb.x0 - bb.x0, bb.x1 - fb.x1, fb.y0 - bb.y0, bb.y1 - fb.y1)
        if over > tol_px:
            problems.append(f"越界：“{s[:30]}”超出画布 {over / fig.dpi * 72:.1f} pt")
        if t.get_fontsize() < min_pt - 1e-6:
            problems.append(f"字号过小：“{s[:30]}”为 {t.get_fontsize():.1f} pt，下限 {min_pt:g} pt")
    # 两两检查外接矩形是否相交；旋转 45° 之类的文字按外接矩形判断，可能误报
    for (s1, b1, _), (s2, b2, _) in itertools.combinations(boxes, 2):
        w = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
        h = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
        if w > tol_px and h > tol_px:
            problems.append(f"重叠：“{s1[:20]}”与“{s2[:20]}”")
    return problems


def _walk_fonts(resources, found, seen):
    """递归收集页面资源里的字体，包含被 \\includegraphics 嵌进来的图（Form XObject）。"""
    if resources is None:
        return
    resources = resources.get_object()
    for name, ref in (resources.get("/Font") or {}).items():
        font = ref.get_object()
        subtype = str(font.get("/Subtype"))
        desc = font.get("/FontDescriptor")
        if desc is None and "/DescendantFonts" in font:
            desc = font["/DescendantFonts"][0].get_object().get("/FontDescriptor")
        desc = desc.get_object() if desc is not None else {}
        embedded = subtype == "/Type3" or any(
            k in desc for k in ("/FontFile", "/FontFile2", "/FontFile3"))
        found.add((str(font.get("/BaseFont", name)), subtype, embedded))
    for _, ref in (resources.get("/XObject") or {}).items():
        xobj = ref.get_object()
        key = getattr(ref, "idnum", id(xobj))
        if xobj.get("/Subtype") == "/Form" and key not in seen:
            seen.add(key)
            _walk_fonts(xobj.get("/Resources"), found, seen)


def audit_pdf(path, expect_width_in=None, tol_in=0.01):
    """检查一个 PDF（单张图或整篇论文）。返回问题列表。"""
    from pypdf import PdfReader

    problems, found, seen = [], set(), set()
    reader = PdfReader(path)
    for i, page in enumerate(reader.pages, 1):
        w_in = float(page.mediabox.width) / 72.0
        if expect_width_in is not None and abs(w_in - expect_width_in) > tol_in:
            problems.append(f"第 {i} 页宽 {w_in:.3f} in，应为 {expect_width_in:.3f} in")
        _walk_fonts(page.get("/Resources"), found, seen)
    for name, subtype, embedded in sorted(found):
        if subtype == "/Type3":
            problems.append(f"Type 3 字体：{name}（设置 pdf.fonttype = 42 后重新导出）")
        elif not embedded:
            problems.append(f"字体未嵌入：{name}（{subtype}）")
    return problems


def image_ppi(path):
    """返回 [(页码, 宽px, 高px, x-ppi, y-ppi)]；没有装 pdfimages 时返回 None。"""
    if shutil.which("pdfimages") is None:
        return None
    out = subprocess.run(["pdfimages", "-list", path], capture_output=True,
                         text=True, check=True).stdout.splitlines()[2:]
    rows = []
    for line in out:
        f = line.split()
        if len(f) >= 14 and f[2] == "image":
            rows.append((int(f[0]), int(f[3]), int(f[4]), int(f[12]), int(f[13])))
    return rows


if __name__ == "__main__":
    from pypdf import PdfReader

    args, widths = sys.argv[1:], []
    if "--widths" in args:
        k = args.index("--widths")
        widths = [float(v) for v in args[k + 1].split(",")]
        del args[k:k + 2]
    bad = 0
    for pdf in args:
        target = None
        w = float(PdfReader(pdf).pages[0].mediabox.width) / 72.0
        if widths and w < 8.0:                      # 8 in 以上视为整页论文，不查宽度
            target = min(widths, key=lambda v: abs(v - w))   # 向最近的标准宽度对齐
        issues = audit_pdf(pdf, expect_width_in=target)
        for _, px_w, px_h, xppi, yppi in image_ppi(pdf) or []:
            if min(xppi, yppi) < 300:
                issues.append(f"位图 {px_w}×{px_h} px 只有 {min(xppi, yppi)} ppi，低于 300")
        print(("FAIL " if issues else "OK   ") + pdf)
        for msg in issues:
            print("     - " + msg)
        bad += bool(issues)
    sys.exit(1 if bad else 0)
