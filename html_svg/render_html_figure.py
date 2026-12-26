"""render_html_figure.py —— 1:1 Physical-Dimension HTML+SVG to Lossless Vector PDF & 300 DPI PNG CLI.

Renders an academic HTML/CSS + inline SVG + cropped real-robot photo template via headless
Chromium / Chrome / Microsoft Edge at exact 1:1 physical print dimensions (`@page { size: W H; margin: 0; }`),
normalizes the single-page PDF MediaBox/CropBox and strips browser metadata via `pypdf`, exports a
high-resolution `.png` preview via `pymupdf` (or `pdftoppm`), and validates exact width, embedded
TrueType fonts, and zero Type 3 fonts with `figcheck.py`.

Usage:
    python html_svg/render_html_figure.py html_svg/starter.html --width-in 3.487 --height-in 2.200
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import figcheck  # noqa: E402


BROWSER_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
]


def find_browser(explicit: str | None = None) -> str:
    """Locate headless Chromium / Google Chrome / Microsoft Edge executable."""
    if explicit:
        p = Path(explicit)
        if p.exists():
            return str(p)
        w = shutil.which(explicit)
        if w:
            return w
        raise FileNotFoundError(f"Specified browser not found: {explicit}")

    env_bin = os.environ.get("BROWSER_PDF_BIN")
    if env_bin and Path(env_bin).exists():
        return env_bin

    for cmd in ("msedge", "google-chrome", "chromium", "chromium-browser", "chrome"):
        w = shutil.which(cmd)
        if w:
            return w

    for cand in BROWSER_CANDIDATES:
        if Path(cand).exists():
            return cand

    raise RuntimeError(
        "No Chromium-based browser (Edge / Chrome / Chromium) found. "
        "Pass --browser <path> or set BROWSER_PDF_BIN."
    )


def detect_page_size_in(html_text: str) -> tuple[float | None, float | None]:
    """Extract `@page { size: <W>in <H>in; }` from HTML source if present."""
    m = re.search(
        r"@page\s*\{[^}]*?size\s*:\s*([0-9.]+)\s*in\s+([0-9.]+)\s*in",
        html_text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not m:
        return None, None
    return float(m.group(1)), float(m.group(2))


def inject_exact_page_style(html_text: str, width_in: float, height_in: float) -> str:
    """Ensure exact `@page` physical dimensions and print color fidelity."""
    override = (
        f"\n<style id=\"rpk-page-override\">\n"
        f"  @page {{ size: {width_in:.4f}in {height_in:.4f}in !important; margin: 0 !important; }}\n"
        f"  html, body {{\n"
        f"    width: {width_in:.4f}in !important;\n"
        f"    height: {height_in:.4f}in !important;\n"
        f"    margin: 0 !important;\n"
        f"    padding: 0 !important;\n"
        f"    overflow: hidden !important;\n"
        f"    -webkit-print-color-adjust: exact !important;\n"
        f"    print-color-adjust: exact !important;\n"
        f"  }}\n"
        f"</style>\n"
    )
    if "</head>" in html_text:
        return html_text.replace("</head>", override + "</head>", 1)
    return override + html_text


def normalize_vector_pdf(raw_pdf: Path, out_pdf: Path, width_in: float, height_in: float) -> None:
    """Keep strictly page 1, enforce exact physical pt dimensions (72 pt/in), and strip metadata."""
    from pypdf import PdfReader, PdfWriter, Transformation
    from pypdf.generic import RectangleObject

    reader = PdfReader(str(raw_pdf))
    if not reader.pages:
        raise RuntimeError(f"Browser produced an empty PDF: {raw_pdf}")

    writer = PdfWriter()
    page = writer.add_page(reader.pages[0])
    raw_w = float(page.mediabox.width)
    raw_h = float(page.mediabox.height)
    target_w = round(width_in * 72.0, 4)
    target_h = round(height_in * 72.0, 4)

    # Chromium aligns top-left of CSS body to top-left of raw page (0, raw_h).
    # Translate vertically by (target_h - raw_h) so top-left stays exact when setting [0, 0, target_w, target_h].
    dy = target_h - raw_h
    if abs(dy) > 1e-4:
        page.add_transformation(Transformation().translate(tx=0.0, ty=dy))

    exact_box = RectangleObject((0.0, 0.0, target_w, target_h))
    page.mediabox = exact_box
    page.cropbox = exact_box
    page.trimbox = exact_box
    page.bleedbox = exact_box
    page.artbox = exact_box

    writer.add_metadata(
        {
            "/Producer": "robotics-paper-kit (HTML/SVG 1:1 Vector Engine)",
            "/Creator": "robotics-paper-kit",
            "/Title": out_pdf.stem,
        }
    )
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with open(out_pdf, "wb") as fh:
        writer.write(fh)

    if abs(raw_w - target_w) > 2.0 or abs(raw_h - target_h) > 2.0:
        print(
            f"[warn] Raw browser PDF box ({raw_w/72:.3f}x{raw_h/72:.3f} in) differed noticeably "
            f"from target ({width_in:.3f}x{height_in:.3f} in); normalized to exact box."
        )


def render_png_preview(pdf_path: Path, png_path: Path, dpi: int = 300) -> None:
    """Render a crisp 300 DPI raster preview PNG from the vector PDF."""
    png_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        import pymupdf

        doc = pymupdf.open(str(pdf_path))
        pix = doc[0].get_pixmap(dpi=dpi, alpha=False)
        pix.save(str(png_path))
        doc.close()
        return
    except ImportError:
        pass

    pdftoppm = shutil.which("pdftoppm")
    if pdftoppm:
        prefix = png_path.with_suffix("")
        subprocess.run(
            [pdftoppm, "-png", "-r", str(dpi), "-singlefile", str(pdf_path), str(prefix)],
            check=True,
        )
        return

    raise RuntimeError("Neither `pymupdf` nor `pdftoppm` is installed to render PNG preview.")


def render_html_figure(
    html_path: Path,
    width_in: float | None = None,
    height_in: float | None = None,
    out_pdf: Path | None = None,
    out_png: Path | None = None,
    dpi: int = 300,
    browser: str | None = None,
    run_check: bool = True,
) -> tuple[Path, Path]:
    html_path = html_path.resolve()
    if not html_path.exists():
        raise FileNotFoundError(f"HTML template not found: {html_path}")

    html_text = html_path.read_text(encoding="utf-8")
    det_w, det_h = detect_page_size_in(html_text)
    w_in = width_in if width_in is not None else det_w
    h_in = height_in if height_in is not None else det_h
    if w_in is None or h_in is None:
        raise ValueError(
            f"Could not determine page size from {html_path.name}; pass --width-in and --height-in."
        )

    out_pdf = (out_pdf or html_path.with_suffix(".pdf")).resolve()
    out_png = (out_png or html_path.with_suffix(".png")).resolve()
    browser_exe = find_browser(browser)

    # Stage temporary HTML in the same folder so relative `assets/...` paths resolve identically
    staged_html = html_path.parent / f"._rpk_tmp_{os.getpid()}_{html_path.name}"
    staged_html.write_text(inject_exact_page_style(html_text, w_in, h_in), encoding="utf-8")

    try:
        with tempfile.TemporaryDirectory(prefix="rpk_edge_profile_") as profile_dir:
            raw_pdf = Path(profile_dir) / "raw_print.pdf"
            cmd = [
                browser_exe,
                "--headless",
                "--disable-gpu",
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-extensions",
                "--disable-sync",
                f"--user-data-dir={profile_dir}",
                "--no-pdf-header-footer",
                "--print-to-pdf-no-header",
                "--run-all-compositor-stages-before-draw",
                "--virtual-time-budget=2000",
                f"--print-to-pdf={raw_pdf}",
                staged_html.as_uri(),
            ]
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            if not raw_pdf.exists():
                raise RuntimeError(
                    f"Headless browser failed to produce PDF (exit {proc.returncode}):\n"
                    f"STDOUT: {proc.stdout}\nSTDERR: {proc.stderr}"
                )
            normalize_vector_pdf(raw_pdf, out_pdf, w_in, h_in)
    finally:
        staged_html.unlink(missing_ok=True)

    render_png_preview(out_pdf, out_png, dpi=dpi)

    if run_check:
        issues = figcheck.audit_pdf(str(out_pdf), expect_width_in=w_in)
        for _, px_w, px_h, xppi, yppi in figcheck.image_ppi(str(out_pdf)) or []:
            if min(xppi, yppi) < 300:
                issues.append(f"Embedded bitmap {px_w}x{px_h} px is {min(xppi, yppi)} ppi (< 300)")
        status = "FAIL" if issues else "OK  "
        print(f"[{status}] {out_pdf} ({w_in:.3f} x {h_in:.3f} in) | preview: {out_png.name} ({dpi} DPI)")
        for msg in issues:
            print(f"       - {msg}")
        if issues:
            raise RuntimeError(f"figcheck failed on {out_pdf.name} with {len(issues)} issue(s).")

    return out_pdf, out_png


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render HTML+SVG academic figure template to 1:1 lossless vector PDF + 300 DPI PNG."
    )
    parser.add_argument("html", type=Path, help="Path to input .html figure template")
    parser.add_argument("--width-in", type=float, default=None, help="Exact physical width in inches (e.g. 3.487 or 7.140)")
    parser.add_argument("--height-in", type=float, default=None, help="Exact physical height in inches (e.g. 2.650)")
    parser.add_argument("--out-pdf", type=Path, default=None, help="Output PDF path (defaults to <html_stem>.pdf)")
    parser.add_argument("--out-png", type=Path, default=None, help="Output PNG preview path (defaults to <html_stem>.png)")
    parser.add_argument("--dpi", type=int, default=300, help="Preview PNG resolution in DPI (default: 300)")
    parser.add_argument("--browser", type=str, default=None, help="Explicit path to Chrome / Edge / Chromium binary")
    parser.add_argument("--no-check", action="store_true", help="Skip figcheck.py PDF validation")
    args = parser.parse_args()

    render_html_figure(
        html_path=args.html,
        width_in=args.width_in,
        height_in=args.height_in,
        out_pdf=args.out_pdf,
        out_png=args.out_png,
        dpi=args.dpi,
        browser=args.browser,
        run_check=not args.no_check,
    )


if __name__ == "__main__":
    main()
