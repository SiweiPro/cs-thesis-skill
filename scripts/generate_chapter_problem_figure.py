#!/usr/bin/env python3
"""Generate native editable per-chapter key-problem figures (.pptx + mid_results.pptx).

Also supports scoped matte-academic box restyling (--restyle-boxes-only) and single-slide
safe regeneration (--only-slide N) to prevent overwriting already-approved slides.

Usage:
    # Build main deck + editable sub-figure mid_results.pptx
    python3 scripts/generate_chapter_problem_figure.py \
        --config templates/example-chapter-problem-2x3.json \
        --pptx out/chapter_problems.pptx \
        --mid-pptx out/intro_mid_results.pptx \
        --palette deep_navy

    # Update only slide 2 of an existing deck (creates automatic .bak.pptx backup)
    python3 scripts/generate_chapter_problem_figure.py \
        --config figures/chapter-problems.json \
        --pptx figures/chapter_problems.pptx \
        --only-slide 2

    # Scoped restyle: only change filled white-text structural boxes to matte deep_navy
    python3 scripts/generate_chapter_problem_figure.py \
        --restyle-boxes-only figures/existing_intro.pptx \
        --palette deep_navy
"""

from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Matte low-saturation academic palettes (zero plastic gradients)
PALETTES: Dict[str, Dict[str, str]] = {
    "deep_navy": {
        "box": "#143270",
        "soft": "#EEF3FA",
        "border": "#3B5B92",
        "accent": "#C55A11",
        "accent_soft": "#FFF4EB",
        "teal": "#1C7C70",
        "teal_soft": "#EAF6F4",
        "red": "#B83B33",
        "red_soft": "#FDEEEE",
    },
    "oxford_blue": {
        "box": "#263F66",
        "soft": "#F0F4F9",
        "border": "#526D96",
        "accent": "#C55A11",
        "accent_soft": "#FFF4EB",
        "teal": "#1C7C70",
        "teal_soft": "#EAF6F4",
        "red": "#B83B33",
        "red_soft": "#FDEEEE",
    },
    "deep_teal": {
        "box": "#1E4D5C",
        "soft": "#EDF6F8",
        "border": "#447A8A",
        "accent": "#C55A11",
        "accent_soft": "#FFF4EB",
        "teal": "#2E7D6B",
        "teal_soft": "#EAF6F2",
        "red": "#B83B33",
        "red_soft": "#FDEEEE",
    },
    "deep_indigo": {
        "box": "#3D3466",
        "soft": "#F4F2FA",
        "border": "#6A5E99",
        "accent": "#C55A11",
        "accent_soft": "#FFF4EB",
        "teal": "#1C7C70",
        "teal_soft": "#EAF6F4",
        "red": "#B83B33",
        "red_soft": "#FDEEEE",
    },
}

WHITE = "#FFFFFF"
TEXT_DARK = "#262626"
TEXT_MUTED = "#595959"
GRAY_FILL = "#F2F4F7"
GRAY_BORDER = "#B8C0CC"
FONT_ZH_DEFAULT = "PingFang SC"


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _import_pptx():
    try:
        from lxml import etree
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
        from pptx.oxml.ns import qn
        from pptx.util import Inches, Pt
        return etree, Presentation, RGBColor, MSO_SHAPE, MSO_ANCHOR, PP_ALIGN, qn, Inches, Pt
    except ImportError as exc:
        raise RuntimeError(
            "python-pptx is required. Install via: pip install python-pptx"
        ) from exc


class DrawContext:
    """Thin wrapper around python-pptx ensuring flat matte styling and macOS-safe bold fonts."""

    def __init__(self, slide, palette: Dict[str, str], font_name: str = FONT_ZH_DEFAULT):
        (
            self.etree,
            self.Presentation,
            self.RGBColor,
            self.MSO_SHAPE,
            self.MSO_ANCHOR,
            self.PP_ALIGN,
            self.qn,
            self.Inches,
            self.Pt,
        ) = _import_pptx()
        self.slide = slide
        self.pal = palette
        self.font_name = font_name

    def disable_shadow(self, shape) -> None:
        shape.shadow.inherit = False
        spPr = shape._element.spPr
        eff = spPr.find(self.qn("a:effectLst"))
        if eff is not None:
            spPr.remove(eff)
        self.etree.SubElement(spPr, self.qn("a:effectLst"))

    def set_run_font(self, run, size_pt: float, bold: bool, color_hex: str, baseline: Optional[int] = None) -> None:
        run.font.name = self.font_name
        run.font.size = self.Pt(size_pt)
        run.font.bold = bold
        run.font.color.rgb = self.RGBColor(*hex_to_rgb(color_hex))
        rPr = run._r.get_or_add_rPr()
        if baseline is not None:
            rPr.set("baseline", str(baseline))
        for tag in ("a:latin", "a:ea", "a:cs"):
            el = rPr.find(self.qn(tag))
            if el is None:
                el = self.etree.SubElement(rPr, self.qn(tag))
            el.set("typeface", self.font_name)

    def add_formatted_runs(self, p, text: str, size_pt: float, bold: bool, color_hex: str) -> None:
        parts = re.split(r"(_\{[^}]+\})", text)
        for part in parts:
            if not part:
                continue
            r = p.add_run()
            if part.startswith("_{") and part.endswith("}"):
                r.text = part[2:-1]
                self.set_run_font(r, max(6.5, size_pt * 0.76), bold, color_hex, baseline=-25000)
            else:
                r.text = part
                self.set_run_font(r, size_pt, bold, color_hex)

    def box(
        self,
        text: str,
        x: float,
        y: float,
        w: float,
        h: float,
        size_pt: float = 11.0,
        bold: bool = False,
        color: str = TEXT_DARK,
        fill: Optional[str] = WHITE,
        border: Optional[str] = None,
        border_pt: float = 1.2,
        rounded: bool = True,
        radius: float = 0.14,
        dashed: bool = False,
        align: str = "center",
        valign: str = "middle",
        margins: Tuple[float, float, float, float] = (0.05, 0.05, 0.03, 0.03),
    ):
        if fill is not None or border is not None:
            stype = self.MSO_SHAPE.ROUNDED_RECTANGLE if rounded else self.MSO_SHAPE.RECTANGLE
            sh = self.slide.shapes.add_shape(stype, self.Inches(x), self.Inches(y), self.Inches(w), self.Inches(h))
            self.disable_shadow(sh)
            if rounded:
                sh.adjustments[0] = radius
            if fill is not None:
                sh.fill.solid()
                sh.fill.fore_color.rgb = self.RGBColor(*hex_to_rgb(fill))
            else:
                sh.fill.background()
            if border is not None:
                sh.line.color.rgb = self.RGBColor(*hex_to_rgb(border))
                sh.line.width = self.Pt(border_pt)
                if dashed:
                    ln = sh._element.spPr.find(self.qn("a:ln"))
                    if ln is not None:
                        prst = self.etree.SubElement(ln, self.qn("a:prstDash"))
                        prst.set("val", "dash")
            else:
                sh.line.fill.background()
        else:
            sh = self.slide.shapes.add_textbox(self.Inches(x), self.Inches(y), self.Inches(w), self.Inches(h))

        tf = sh.text_frame
        tf.clear()
        tf.word_wrap = True
        tf.margin_left = self.Inches(margins[0])
        tf.margin_right = self.Inches(margins[1])
        tf.margin_top = self.Inches(margins[2])
        tf.margin_bottom = self.Inches(margins[3])
        tf.vertical_anchor = {
            "top": self.MSO_ANCHOR.TOP,
            "middle": self.MSO_ANCHOR.MIDDLE,
            "bottom": self.MSO_ANCHOR.BOTTOM,
        }[valign]
        p_align = {
            "left": self.PP_ALIGN.LEFT,
            "center": self.PP_ALIGN.CENTER,
            "right": self.PP_ALIGN.RIGHT,
        }[align]
        if text:
            for idx, line in enumerate(text.split("\n")):
                p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
                p.alignment = p_align
                p.space_before = self.Pt(0 if idx == 0 else 2)
                p.space_after = self.Pt(0)
                self.add_formatted_runs(p, line, size_pt, bold, color)
        return sh

    def line_arrow(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        color: str,
        width_pt: float = 1.6,
        dashed: bool = False,
        arrow_start: bool = False,
        arrow_end: bool = True,
    ):
        fb = self.slide.shapes.build_freeform(self.Inches(x0), self.Inches(y0))
        fb.add_line_segments([(self.Inches(x1), self.Inches(y1))], close=False)
        sh = fb.convert_to_shape()
        self.disable_shadow(sh)
        sh.fill.background()
        sh.line.color.rgb = self.RGBColor(*hex_to_rgb(color))
        sh.line.width = self.Pt(width_pt)
        ln = sh._element.spPr.find(self.qn("a:ln"))
        if ln is not None:
            if dashed:
                prst = self.etree.SubElement(ln, self.qn("a:prstDash"))
                prst.set("val", "dash")
            if arrow_start:
                head = self.etree.SubElement(ln, self.qn("a:headEnd"))
                head.set("type", "triangle")
                head.set("w", "med")
                head.set("len", "med")
            if arrow_end:
                tail = self.etree.SubElement(ln, self.qn("a:tailEnd"))
                tail.set("type", "triangle")
                tail.set("w", "med")
                tail.set("len", "med")
        return sh

    def block_arrow(self, x: float, y: float, w: float, h: float, direction: str, color: str):
        kind = {
            "right": self.MSO_SHAPE.RIGHT_ARROW,
            "left": self.MSO_SHAPE.LEFT_ARROW,
            "down": self.MSO_SHAPE.DOWN_ARROW,
            "left_right": self.MSO_SHAPE.LEFT_RIGHT_ARROW,
        }[direction]
        sh = self.slide.shapes.add_shape(kind, self.Inches(x), self.Inches(y), self.Inches(w), self.Inches(h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = self.RGBColor(*hex_to_rgb(color))
        sh.line.fill.background()
        self.disable_shadow(sh)
        return sh

    def tilted_bar(self, x0: float, y0: float, x1: float, y1: float, thickness: float, color: str):
        """Draw an exact tilted beam as a 4-vertex closed polygon (100% angle-safe across PowerPoint/Keynote/QuickLook)."""
        dx, dy = x1 - x0, y1 - y0
        length = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / length * (thickness / 2.0), dx / length * (thickness / 2.0)
        pts = [
            (x0 + nx, y0 + ny),
            (x1 + nx, y1 + ny),
            (x1 - nx, y1 - ny),
            (x0 - nx, y0 - ny),
        ]
        fb = self.slide.shapes.build_freeform(self.Inches(pts[0][0]), self.Inches(pts[0][1]))
        fb.add_line_segments([(self.Inches(px), self.Inches(py)) for px, py in pts[1:]], close=True)
        sh = fb.convert_to_shape()
        self.disable_shadow(sh)
        sh.fill.solid()
        sh.fill.fore_color.rgb = self.RGBColor(*hex_to_rgb(color))
        sh.line.fill.background()
        return sh

    def gaussian(self, x0: float, y_base: float, w: float, max_h: float, mu: float, sigma: float, stroke: str, fill: str):
        n = 28
        pts = []
        for i in range(n + 1):
            u = i / n
            x = x0 + u * w
            g = math.exp(-0.5 * ((u - mu) / sigma) ** 2)
            y = y_base - g * max_h
            pts.append((x, y))
        fb_area = self.slide.shapes.build_freeform(self.Inches(x0), self.Inches(y_base))
        fb_area.add_line_segments(
            [(self.Inches(px), self.Inches(py)) for px, py in pts] + [(self.Inches(x0 + w), self.Inches(y_base))],
            close=True,
        )
        area = fb_area.convert_to_shape()
        self.disable_shadow(area)
        area.fill.solid()
        area.fill.fore_color.rgb = self.RGBColor(*hex_to_rgb(fill))
        area.line.fill.background()

        fb = self.slide.shapes.build_freeform(self.Inches(pts[0][0]), self.Inches(pts[0][1]))
        fb.add_line_segments([(self.Inches(px), self.Inches(py)) for px, py in pts[1:]], close=False)
        curve = fb.convert_to_shape()
        self.disable_shadow(curve)
        curve.fill.background()
        curve.line.color.rgb = self.RGBColor(*hex_to_rgb(stroke))
        curve.line.width = self.Pt(2.0)

    def circle(self, cx: float, cy: float, r: float, fill: str, border: Optional[str] = None, border_pt: float = 1.2, dashed: bool = False):
        sh = self.slide.shapes.add_shape(
            self.MSO_SHAPE.OVAL, self.Inches(cx - r), self.Inches(cy - r), self.Inches(2 * r), self.Inches(2 * r)
        )
        self.disable_shadow(sh)
        if fill:
            sh.fill.solid()
            sh.fill.fore_color.rgb = self.RGBColor(*hex_to_rgb(fill))
        else:
            sh.fill.background()
        if border:
            sh.line.color.rgb = self.RGBColor(*hex_to_rgb(border))
            sh.line.width = self.Pt(border_pt)
            if dashed:
                ln = sh._element.spPr.find(self.qn("a:ln"))
                if ln is not None:
                    prst = self.etree.SubElement(ln, self.qn("a:prstDash"))
                    prst.set("val", "dash")
        else:
            sh.line.fill.background()
        return sh

    def picture_fit(self, img_path: str, x: float, y: float, w: float, h: float):
        try:
            from PIL import Image
            with Image.open(img_path) as im:
                iw, ih = im.size
        except Exception:
            iw, ih = 16, 9
        aspect = iw / ih
        if w / h > aspect:
            dh = h
            dw = dh * aspect
        else:
            dw = w
            dh = dw / aspect
        return self.slide.shapes.add_picture(
            img_path, self.Inches(x + (w - dw) / 2.0), self.Inches(y + (h - dh) / 2.0), self.Inches(dw), self.Inches(dh)
        )


# =============================================================================
# Reusable Visual Metaphor Renderers (Picture + Minimal Phrase)
# =============================================================================
def draw_visual_metaphor(ctx: DrawContext, visual: Dict[str, Any], x: float, y: float, w: float, h: float, base_dir: Path) -> None:
    vtype = visual.get("type", "tags")
    pal = ctx.pal

    if vtype == "image" and visual.get("path"):
        img_p = Path(visual["path"])
        if not img_p.is_absolute():
            img_p = base_dir / img_p
        if img_p.exists():
            ctx.picture_fit(str(img_p), x + 0.04, y + 0.04, w - 0.08, h - 0.08)
            return

    if vtype == "distribution_drift":
        labels = visual.get("labels") or ["旧分布 P_{t}", "新分布 P_{t+k}"]
        note = visual.get("note", "分布漂移")
        yb = y + h * 0.78
        mh = h * 0.56
        ctx.gaussian(x + w * 0.06, yb, w * 0.54, mh, 0.42, 0.19, pal["border"], pal["soft"])
        ctx.gaussian(x + w * 0.36, yb, w * 0.58, mh * 0.92, 0.58, 0.19, pal["accent"], pal["accent_soft"])
        ctx.line_arrow(x + w * 0.05, yb, x + w * 0.95, yb, GRAY_BORDER, width_pt=1.0, arrow_end=True)
        ctx.line_arrow(x + w * 0.32, y + h * 0.28, x + w * 0.66, y + h * 0.28, pal["red"], width_pt=2.0, arrow_end=True)
        ctx.box(note, x + w * 0.30, y + h * 0.04, w * 0.40, h * 0.20, size_pt=9.5, bold=True, color=pal["red"], fill=None)
        ctx.box(labels[0], x + w * 0.05, yb + 0.02, w * 0.42, h * 0.20, size_pt=9.0, bold=True, color=pal["border"], fill=None)
        if len(labels) > 1:
            ctx.box(labels[1], x + w * 0.52, yb + 0.02, w * 0.44, h * 0.20, size_pt=9.0, bold=True, color=pal["accent"], fill=None)
        return

    if vtype == "long_range_chain":
        nodes = visual.get("nodes") or ["t_{1}", "t_{2}", "...", "t_{k}", "t_{T}"]
        note = visual.get("note", "远距依赖截断")
        nn = len(nodes)
        nw = min(0.56, (w - 0.16) / (nn * 1.38))
        nh = min(0.36, h * 0.28)
        gap = (w - 0.16 - nn * nw) / max(1, nn - 1)
        cy = y + h * 0.58
        centers = []
        for idx, lbl in enumerate(nodes):
            nx = x + 0.08 + idx * (nw + gap)
            is_key = idx in (0, nn - 1)
            fill = pal["accent_soft"] if idx == 0 else (pal["soft"] if idx == nn - 1 else GRAY_FILL)
            bdr = pal["accent"] if idx == 0 else (pal["border"] if idx == nn - 1 else GRAY_BORDER)
            ctx.box(lbl, nx, cy - nh / 2, nw, nh, size_pt=9.5, bold=is_key, color=TEXT_DARK, fill=fill, border=bdr, border_pt=1.2, radius=0.22)
            centers.append((nx + nw / 2, cy))
            if idx < nn - 1:
                ctx.line_arrow(nx + nw + 0.02, cy, nx + nw + gap - 0.02, cy, GRAY_BORDER, width_pt=1.2)
        # Long-range dependency bridge above nodes
        x_start, y_top = centers[0][0], cy - nh / 2 - 0.04
        x_end = centers[-1][0]
        arc_y = y + h * 0.20
        ctx.line_arrow(x_start, y_top, x_start, arc_y, pal["red"], width_pt=1.6, dashed=True, arrow_end=False)
        ctx.line_arrow(x_start, arc_y, x_end, arc_y, pal["red"], width_pt=1.6, dashed=True, arrow_end=False)
        ctx.line_arrow(x_end, arc_y, x_end, y_top, pal["red"], width_pt=1.6, dashed=True, arrow_end=True)
        # Red window-truncation barrier near the middle
        bx = x + w * 0.62
        ctx.line_arrow(bx, y + h * 0.12, bx, y + h * 0.86, pal["red"], width_pt=1.8, dashed=True, arrow_end=False)
        ctx.box(note, x + w * 0.16, y + h * 0.02, w * 0.68, h * 0.18, size_pt=9.5, bold=True, color=pal["red"], fill=None)
        return

    if vtype == "context_break":
        left_lbl = visual.get("left_label", "前缀段 A")
        right_lbl = visual.get("right_label", "后续段 B")
        note = visual.get("note", "上下文断裂")
        bh = min(0.46, h * 0.34)
        by = y + h * 0.42
        bw = w * 0.34
        ctx.box(left_lbl, x + w * 0.05, by, bw, bh, size_pt=9.8, bold=True, color=pal["box"], fill=pal["soft"], border=pal["border"], border_pt=1.4, radius=0.14)
        ctx.box(right_lbl, x + w * 0.61, by, bw, bh, size_pt=9.8, bold=True, color=pal["accent"], fill=pal["accent_soft"], border=pal["accent"], border_pt=1.4, radius=0.14)
        # Bold red break marker in center
        cx = x + w * 0.50
        ctx.box("✕", cx - 0.16, by + (bh - 0.30) / 2, 0.32, 0.30, size_pt=12.0, bold=True, color=WHITE, fill=pal["red"], border=None, radius=0.45)
        ctx.line_arrow(x + w * 0.05 + bw + 0.02, by + bh / 2, cx - 0.18, by + bh / 2, pal["red"], width_pt=1.5, dashed=True, arrow_end=False)
        ctx.line_arrow(cx + 0.18, by + bh / 2, x + w * 0.61 - 0.02, by + bh / 2, pal["red"], width_pt=1.5, dashed=True, arrow_end=False)
        ctx.box(note, x + w * 0.18, y + h * 0.10, w * 0.64, h * 0.22, size_pt=10.0, bold=True, color=pal["red"], fill=pal["red_soft"], border=pal["red"], border_pt=1.0, radius=0.25)
        return

    if vtype == "vertical_skew":
        left_title = visual.get("left_label", "长任务 A")
        right_title = visual.get("right_label", "短任务 B")
        left_items = visual.get("left_items") or ["片段 1", "片段 2", "片段 3"]
        right_items = visual.get("right_items") or ["片段 1"]
        note = visual.get("note", "拆分数悬殊")
        col_w = w * 0.36
        lx = x + w * 0.09
        rx = x + w * 0.55
        base_y = y + h * 0.80
        item_h = min(0.30, (h * 0.56) / max(len(left_items), 3))
        gap = 0.05
        for idx, txt in enumerate(left_items):
            iy = base_y - (idx + 1) * item_h - idx * gap
            ctx.box(txt, lx, iy, col_w, item_h, size_pt=9.0, bold=True, color=pal["accent"], fill=pal["accent_soft"], border=pal["accent"], border_pt=1.2, radius=0.14)
        for idx, txt in enumerate(right_items):
            iy = base_y - (idx + 1) * item_h - idx * gap
            ctx.box(txt, rx, iy, col_w, item_h, size_pt=9.0, bold=True, color=pal["border"], fill=pal["soft"], border=pal["border"], border_pt=1.2, radius=0.14)
        ctx.box(left_title, lx, base_y + 0.03, col_w, h * 0.18, size_pt=9.0, bold=True, color=TEXT_DARK, fill=None)
        ctx.box(right_title, rx, base_y + 0.03, col_w, h * 0.18, size_pt=9.0, bold=True, color=TEXT_DARK, fill=None)
        ctx.box(note, x + w * 0.52, y + h * 0.12, w * 0.42, h * 0.22, size_pt=9.5, bold=True, color=pal["red"], fill=pal["red_soft"], border=pal["red"], border_pt=1.0, radius=0.25)
        return

    if vtype == "tilted_balance":
        left_lbl = visual.get("left_label", "多段轨迹")
        right_lbl = visual.get("right_label", "单段轨迹")
        note = visual.get("note", "样本级权重失衡")
        cx = x + w * 0.50
        fulcrum_y = y + h * 0.66
        # Fulcrum triangle
        tri = ctx.slide.shapes.add_shape(
            ctx.MSO_SHAPE.ISOSCELES_TRIANGLE, ctx.Inches(cx - 0.15), ctx.Inches(fulcrum_y), ctx.Inches(0.30), ctx.Inches(0.22)
        )
        ctx.disable_shadow(tri)
        tri.fill.solid()
        tri.fill.fore_color.rgb = ctx.RGBColor(*hex_to_rgb(pal["box"]))
        tri.line.fill.background()
        # Exact tilted beam: left end LOWER (heavy, 3 blocks), right end HIGHER (light, 1 block)
        lx, ly = x + w * 0.18, fulcrum_y + 0.10
        rx, ry = x + w * 0.82, fulcrum_y - 0.14
        ctx.tilted_bar(lx, ly, rx, ry, 0.042, pal["box"])
        # 3 stacked weights resting on lowered left pan
        bw, bh = w * 0.25, 0.145
        for k in range(3):
            ctx.box("", lx - bw / 2, ly - 0.03 - (k + 1) * (bh + 0.025), bw, bh, fill=pal["accent_soft"], border=pal["accent"], border_pt=1.2, radius=0.16)
        # 1 weight resting on lifted right pan
        ctx.box("", rx - bw / 2, ry - 0.03 - bh - 0.025, bw, bh, fill=pal["soft"], border=pal["border"], border_pt=1.2, radius=0.16)
        # Clean labels cleanly below beam ends (no line wrap / overlap)
        lbl_w = w * 0.44
        ctx.box(left_lbl, x + w * 0.02, ly + 0.05, lbl_w, 0.24, size_pt=8.8, bold=True, color=pal["accent"], fill=None)
        ctx.box(right_lbl, x + w * 0.54, ry + 0.08, lbl_w, 0.24, size_pt=8.8, bold=True, color=pal["border"], fill=None)
        ctx.box(note, x + w * 0.20, y + h * 0.02, w * 0.60, h * 0.21, size_pt=9.6, bold=True, color=pal["red"], fill=pal["red_soft"], border=pal["red"], border_pt=1.0, radius=0.25)
        return

    if vtype == "exploration_expand":
        narrow = visual.get("narrow_label", "局部塌缩")
        wide = visual.get("wide_label", "外部经验拓展")
        r_outer = min(w * 0.34, h * 0.38)
        r_inner = min(w * 0.18, h * 0.22)
        # Outer expanded exploration space (shifted slightly down to leave crisp room for top label)
        ctx.circle(x + w * 0.54, y + h * 0.60, r_outer, fill=pal["teal_soft"], border=pal["teal"], border_pt=1.5, dashed=True)
        # Inner collapsed space
        ctx.circle(x + w * 0.34, y + h * 0.64, r_inner, fill=pal["red_soft"], border=pal["red"], border_pt=1.5)
        ctx.box(narrow, x + w * 0.16, y + h * 0.54, w * 0.36, h * 0.20, size_pt=8.6, bold=True, color=pal["red"], fill=None)
        ctx.line_arrow(x + w * 0.48, y + h * 0.58, x + w * 0.72, y + h * 0.46, pal["teal"], width_pt=2.0, arrow_end=True)
        ctx.box(wide, x + w * 0.28, y + h * 0.02, w * 0.64, h * 0.18, size_pt=9.2, bold=True, color=pal["teal"], fill=None)
        return

    # Default concise phrase/tag flow (2-3 compact pills)
    items = visual.get("items") or [visual.get("note", "核心机制示意")]
    n = len(items)
    bh = min(0.38, (h - 0.14 - 0.16 * (n - 1)) / max(1, n))
    total_h = n * bh + 0.16 * (n - 1)
    start_y = y + (h - total_h) / 2.0
    for idx, txt in enumerate(items):
        iy = start_y + idx * (bh + 0.16)
        ctx.box(txt, x + 0.10, iy, w - 0.20, bh, size_pt=9.8, bold=True, color=TEXT_DARK, fill=pal["soft"], border=pal["border"], border_pt=1.2, radius=0.16)
        if idx < n - 1:
            ctx.block_arrow(x + w / 2 - 0.09, iy + bh + 0.02, 0.18, 0.12, "down", pal["border"])


# =============================================================================
# Layout Renderers
# =============================================================================
def draw_matrix_2x3(ctx: DrawContext, spec: Dict[str, Any], base_dir: Path, mid_panels: List[Tuple[str, Dict[str, Any]]]) -> None:
    """Classic 2x3 Problem-Contradiction-Solution symmetric matrix."""
    pal = ctx.pal
    # Header bar
    ctx.box(
        spec["title"],
        0.34,
        0.20,
        12.65,
        0.54,
        size_pt=16.0,
        bold=True,
        color=WHITE,
        fill=pal["box"],
        border=None,
        radius=0.14,
    )

    col_w = 3.55
    gap_x = 1.00
    xs = [0.34, 0.34 + col_w + gap_x, 0.34 + 2 * (col_w + gap_x)]

    # Row 1: Phenomenon A <-> Traditional Baseline <-> Phenomenon B
    r1_y, r1_h = 0.94, 2.95
    r2_y, r2_h = 4.24, 2.98

    panels_top = [
        (spec["top_left"], xs[0], r1_y, col_w, r1_h, pal["border"], WHITE),
        (spec["top_center"], xs[1], r1_y, col_w, r1_h, GRAY_BORDER, GRAY_FILL),
        (spec["top_right"], xs[2], r1_y, col_w, r1_h, pal["border"], WHITE),
    ]
    panels_bot = [
        (spec["bottom_left"], xs[0], r2_y, col_w, r2_h, pal["accent"], WHITE),
        (spec["bottom_center"], xs[1], r2_y, col_w, r2_h, pal["box"], pal["soft"]),
        (spec["bottom_right"], xs[2], r2_y, col_w, r2_h, pal["accent"], WHITE),
    ]

    for panel_spec, px, py, pw, ph, bdr, bg in panels_top + panels_bot:
        is_dashed = panel_spec.get("dashed", True)
        ctx.box("", px, py, pw, ph, fill=bg, border=bdr, border_pt=1.4, rounded=True, radius=0.06, dashed=is_dashed)
        # Matte dark structural title pill
        pill_h = 0.38
        ctx.box(
            panel_spec["heading"],
            px + 0.14,
            py + 0.12,
            pw - 0.28,
            pill_h,
            size_pt=11.5,
            bold=True,
            color=WHITE,
            fill=pal["box"],
            border=None,
            radius=0.22,
        )
        # Visual zone
        vx, vy, vw, vh = px + 0.12, py + 0.56, pw - 0.24, ph - 0.98
        vis = panel_spec.get("visual") or {"type": "tags", "items": panel_spec.get("bullets", [])}
        draw_visual_metaphor(ctx, vis, vx, vy, vw, vh, base_dir)
        if vis.get("type") != "image":
            mid_panels.append((f"{spec['title']} — {panel_spec['heading']}", vis))
        # Bottom concise caption (optional, <=14 chars)
        if panel_spec.get("caption"):
            ctx.box(
                panel_spec["caption"],
                px + 0.12,
                py + ph - 0.36,
                pw - 0.24,
                0.28,
                size_pt=9.6,
                bold=True,
                color=pal["box"],
                fill=None,
            )

    def fmt_pill_label(txt: str) -> str:
        # Cleanly wrap 5-6 char labels into 2 balanced lines so text never clips gap pills
        if "\n" not in txt and len(txt) >= 5:
            mid = (len(txt) + 1) // 2
            return txt[:mid] + "\n" + txt[mid:]
        return txt

    # Top row bidirectional contradiction arrows
    contradictions = spec.get("top_links") or ["矛盾一", "矛盾二"]
    for idx, label in enumerate(contradictions[:2]):
        ax0 = xs[idx] + col_w + 0.08
        ax1 = xs[idx + 1] - 0.08
        ay = r1_y + r1_h * 0.54
        ctx.line_arrow(ax0, ay, ax1, ay, pal["red"], width_pt=2.0, arrow_start=True, arrow_end=True)
        wrapped = fmt_pill_label(label)
        ph_pill = 0.46 if "\n" in wrapped else 0.32
        ctx.box(wrapped, xs[idx] + col_w + 0.06, ay - ph_pill - 0.10, gap_x - 0.12, ph_pill, size_pt=9.0, bold=True, color=pal["red"], fill=pal["red_soft"], border=pal["red"], border_pt=1.0, radius=0.18, margins=(0.02, 0.02, 0.02, 0.02))

    # Vertical causality arrows (Left & Right: Phenomenon -> Challenge)
    vert_labels = spec.get("vertical_links") or ["引发难点", "引发难点"]
    for col_i, lbl in zip((0, 2), vert_labels[:2]):
        cx = xs[col_i] + col_w / 2.0
        ctx.block_arrow(cx - 0.14, r1_y + r1_h + 0.05, 0.28, 0.24, "down", pal["accent"])
        ctx.box(lbl, cx + 0.20, r1_y + r1_h + 0.04, 1.35, 0.26, size_pt=9.2, bold=True, color=pal["accent"], fill=None, align="left")

    # Bottom row mechanism arrows (Center Solution -> Left & Right Challenges)
    mechs = spec.get("bottom_links") or ["核心机制一", "核心机制二"]
    by = r2_y + r2_h * 0.54
    # Center -> Left
    m0 = fmt_pill_label(mechs[0])
    ph0 = 0.46 if "\n" in m0 else 0.34
    ctx.line_arrow(xs[1] - 0.08, by, xs[0] + col_w + 0.08, by, pal["teal"], width_pt=2.2, arrow_end=True)
    ctx.box(m0, xs[0] + col_w + 0.06, by - ph0 - 0.10, gap_x - 0.12, ph0, size_pt=9.0, bold=True, color=pal["teal"], fill=pal["teal_soft"], border=pal["teal"], border_pt=1.0, radius=0.18, margins=(0.02, 0.02, 0.02, 0.02))
    # Center -> Right
    m1 = fmt_pill_label(mechs[1])
    ph1 = 0.46 if "\n" in m1 else 0.34
    ctx.line_arrow(xs[1] + col_w + 0.08, by, xs[2] - 0.08, by, pal["teal"], width_pt=2.2, arrow_end=True)
    ctx.box(m1, xs[1] + col_w + 0.06, by - ph1 - 0.10, gap_x - 0.12, ph1, size_pt=9.0, bold=True, color=pal["teal"], fill=pal["teal_soft"], border=pal["teal"], border_pt=1.0, radius=0.18, margins=(0.02, 0.02, 0.02, 0.02))


def draw_three_col(ctx: DrawContext, spec: Dict[str, Any], base_dir: Path, mid_panels: List[Tuple[str, Dict[str, Any]]]) -> None:
    """Symmetric 3-column Paradigm Shift / Problem -> Bottleneck -> Solution flow."""
    pal = ctx.pal
    ctx.box(
        spec["title"],
        0.34,
        0.20,
        12.65,
        0.54,
        size_pt=16.0,
        bold=True,
        color=WHITE,
        fill=pal["box"],
        border=None,
        radius=0.14,
    )

    cols = spec["columns"]
    col_w = 3.82
    gap_x = 0.59
    xs = [0.34 + i * (col_w + gap_x) for i in range(3)]
    col_y, col_h = 0.96, 6.26
    col_borders = [pal["border"], pal["accent"], pal["teal"]]
    col_bgs = [WHITE, WHITE, pal["soft"]]

    for idx, col_spec in enumerate(cols[:3]):
        cx = xs[idx]
        ctx.box("", cx, col_y, col_w, col_h, fill=col_bgs[idx], border=col_borders[idx], border_pt=1.5, rounded=True, radius=0.05, dashed=True)
        # Top matte structural column title
        ctx.box(
            col_spec["heading"],
            cx + 0.16,
            col_y + 0.14,
            col_w - 0.32,
            0.42,
            size_pt=12.0,
            bold=True,
            color=WHITE,
            fill=pal["box"],
            border=None,
            radius=0.22,
        )

        # Upper card (Phenomenon / Mechanism)
        u_y, u_h = col_y + 0.72, 2.38
        ctx.box("", cx + 0.16, u_y, col_w - 0.32, u_h, fill=WHITE, border=col_borders[idx], border_pt=1.1, rounded=True, radius=0.08)
        ctx.box(col_spec["upper"]["subtitle"], cx + 0.24, u_y + 0.08, col_w - 0.48, 0.30, size_pt=10.5, bold=True, color=col_borders[idx], fill=None)
        u_vis = col_spec["upper"].get("visual") or {"type": "tags", "items": col_spec["upper"].get("bullets", [])}
        draw_visual_metaphor(ctx, u_vis, cx + 0.22, u_y + 0.40, col_w - 0.44, u_h - 0.48, base_dir)
        if u_vis.get("type") != "image":
            mid_panels.append((f"{spec['title']} — {col_spec['heading']}（上）", u_vis))

        # Downward transition arrow inside column
        ctx.block_arrow(cx + col_w / 2 - 0.14, u_y + u_h + 0.09, 0.28, 0.24, "down", col_borders[idx])

        # Lower card (Consequence / Gain)
        l_y, l_h = u_y + u_h + 0.42, 2.18
        ctx.box("", cx + 0.16, l_y, col_w - 0.32, l_h, fill=WHITE, border=col_borders[idx], border_pt=1.1, rounded=True, radius=0.08)
        ctx.box(col_spec["lower"]["subtitle"], cx + 0.24, l_y + 0.08, col_w - 0.48, 0.30, size_pt=10.5, bold=True, color=col_borders[idx], fill=None)
        l_vis = col_spec["lower"].get("visual") or {"type": "tags", "items": col_spec["lower"].get("bullets", [])}
        draw_visual_metaphor(ctx, l_vis, cx + 0.22, l_y + 0.40, col_w - 0.44, l_h - 0.48, base_dir)
        if l_vis.get("type") != "image":
            mid_panels.append((f"{spec['title']} — {col_spec['heading']}（下）", l_vis))

        # Bottom summary status strip
        if col_spec.get("status"):
            ctx.box(
                col_spec["status"],
                cx + 0.16,
                col_y + col_h - 0.44,
                col_w - 0.32,
                0.32,
                size_pt=10.0,
                bold=True,
                color=WHITE,
                fill=pal["box"],
                border=None,
                radius=0.22,
            )

    # Inter-column progression arrows
    col_links = spec.get("column_links") or ["瓶颈暴露", "范式突破"]
    for idx in range(2):
        ax = xs[idx] + col_w + 0.10
        ay = col_y + col_h * 0.48
        ctx.block_arrow(ax, ay, gap_x - 0.20, 0.26, "right", pal["red"])
        ctx.box(col_links[idx], xs[idx] + col_w + 0.02, ay - 0.34, gap_x - 0.04, 0.28, size_pt=8.8, bold=True, color=pal["red"], fill=None)


def render_mid_results_pptx(mid_panels: List[Tuple[str, Dict[str, Any]]], out_path: Path, palette: Dict[str, str], font_name: str) -> None:
    _, Presentation, RGBColor, _, _, _, _, Inches, _ = _import_pptx()
    prs = Presentation()
    prs.slide_width = Inches(10.0)
    prs.slide_height = Inches(6.0)
    for title, vis in mid_panels:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = RGBColor(*hex_to_rgb(WHITE))
        ctx = DrawContext(slide, palette, font_name=font_name)
        ctx.box(title, 0.40, 0.25, 9.20, 0.48, size_pt=14.0, bold=True, color=WHITE, fill=palette["box"], border=None, radius=0.16)
        ctx.box("", 0.60, 0.92, 8.80, 4.70, fill=WHITE, border=palette["border"], border_pt=1.3, rounded=True, radius=0.05, dashed=True)
        draw_visual_metaphor(ctx, vis, 0.85, 1.12, 8.30, 4.30, Path("."))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))


# =============================================================================
# Scoped Structural Box Restyler (Turns 15-20 battle-tested utility)
# =============================================================================
def restyle_boxes_only(pptx_path: Path, palette: Dict[str, str], font_name: str = FONT_ZH_DEFAULT) -> int:
    """Strictly restyle filled white-text structural boxes to matte solid color + bold white font.

    Preserves all dashed borders, lines, arrows, non-white text, and embedded images untouched.
    Always creates a .bak.pptx backup before modifying in place.
    """
    etree, Presentation, RGBColor, _, _, _, qn, _, _ = _import_pptx()
    bak_path = pptx_path.with_suffix(".bak.pptx")
    shutil.copy2(pptx_path, bak_path)

    prs = Presentation(str(pptx_path))
    target_rgb = RGBColor(*hex_to_rgb(palette["box"]))
    changed = 0

    def is_white_text(shape) -> bool:
        if not shape.has_text_frame or not shape.text_frame.text.strip():
            return False
        for p in shape.text_frame.paragraphs:
            for r in p.runs:
                if not r.text.strip():
                    continue
                try:
                    if r.font.color and r.font.color.type == 1:
                        c = r.font.color.rgb
                        if c[0] > 235 and c[1] > 235 and c[2] > 235:
                            return True
                except Exception:
                    pass
        return False

    for slide in prs.slides:
        for sh in slide.shapes:
            if not sh.has_text_frame or not is_white_text(sh):
                continue
            # Only restyle solid- or gradient-filled auto-shapes (never touch unfilled boxes/borders)
            spPr = sh._element.spPr
            has_fill = spPr.find(qn("a:solidFill")) is not None or spPr.find(qn("a:gradFill")) is not None
            if not has_fill:
                continue

            # Replace fill with clean matte solid color and strip borders/shadows
            sh.fill.solid()
            sh.fill.fore_color.rgb = target_rgb
            sh.line.fill.background()
            eff = spPr.find(qn("a:effectLst"))
            if eff is not None:
                spPr.remove(eff)
            etree.SubElement(spPr, qn("a:effectLst"))

            # Enforce explicit bold white text (macOS PowerPoint PingFang SC fix)
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if not r.text.strip():
                        continue
                    r.font.name = font_name
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(255, 255, 255)
                    rPr = r._r.get_or_add_rPr()
                    for tag in ("a:latin", "a:ea", "a:cs"):
                        el = rPr.find(qn(tag))
                        if el is None:
                            el = etree.SubElement(rPr, qn(tag))
                        el.set("typeface", font_name)
            changed += 1

    prs.save(str(pptx_path))
    print(f"[OK] Backup saved: {bak_path}")
    print(f"[OK] Restyled {changed} structural white-text boxes to matte {palette['box']} in {pptx_path}")
    return changed


def build_deck(
    cfg: Dict[str, Any],
    base_dir: Path,
    out_pptx: Path,
    mid_pptx: Optional[Path],
    palette_name: str,
    font_name: str,
    only_slide: Optional[int],
) -> None:
    _, Presentation, RGBColor, _, _, _, _, Inches, _ = _import_pptx()
    palette = PALETTES[palette_name]
    slides_cfg = cfg.get("slides") or [cfg]

    if only_slide is not None:
        if not (1 <= only_slide <= len(slides_cfg)):
            raise ValueError(f"--only-slide {only_slide} out of range 1..{len(slides_cfg)}")

    if only_slide is not None and out_pptx.exists():
        # Safe in-place update of a single slide without touching any other approved slide
        shutil.copy2(out_pptx, out_pptx.with_suffix(".bak.pptx"))
        prs = Presentation(str(out_pptx))
        if only_slide > len(prs.slides):
            raise ValueError(f"Existing deck has {len(prs.slides)} slides; cannot update slide {only_slide}.")
        slide = prs.slides[only_slide - 1]
        for sh in list(slide.shapes):
            sp = sh._element
            sp.getparent().remove(sp)
        target_indices = [(only_slide - 1, slide)]
    else:
        prs = Presentation()
        prs.slide_width = Inches(13.333)
        prs.slide_height = Inches(7.5)
        target_indices = []
        indices_to_build = [only_slide - 1] if only_slide is not None else list(range(len(slides_cfg)))
        for idx in indices_to_build:
            sl = prs.slides.add_slide(prs.slide_layouts[6])
            target_indices.append((idx, sl))

    mid_panels: List[Tuple[str, Dict[str, Any]]] = []
    for idx, slide in target_indices:
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = RGBColor(*hex_to_rgb(WHITE))
        spec = slides_cfg[idx]
        ctx = DrawContext(slide, palette, font_name=font_name)
        layout = spec.get("layout", "matrix_2x3")
        if layout == "matrix_2x3":
            draw_matrix_2x3(ctx, spec, base_dir, mid_panels)
        elif layout == "three_col":
            draw_three_col(ctx, spec, base_dir, mid_panels)
        else:
            raise ValueError(f"Unsupported layout '{layout}'. Expected 'matrix_2x3' or 'three_col'.")

    out_pptx.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_pptx))
    print(f"[OK] Generated editable chapter problem PPTX: {out_pptx} ({len(prs.slides)} slide(s))")

    if mid_pptx is not None and mid_panels:
        render_mid_results_pptx(mid_panels, mid_pptx, palette, font_name=font_name)
        print(f"[OK] Generated editable mid_results PPTX:     {mid_pptx} ({len(mid_panels)} sub-figure slide(s))")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate editable CS thesis per-chapter key-problem figures (.pptx + mid_results.pptx)."
    )
    parser.add_argument("--config", help="Path to JSON configuration file.")
    parser.add_argument("--pptx", help="Output path for main editable .pptx deck.")
    parser.add_argument("--mid-pptx", help="Optional output path for editable sub-figure mid_results.pptx.")
    parser.add_argument(
        "--palette",
        default="deep_navy",
        choices=sorted(PALETTES.keys()),
        help="Matte academic structural box palette (default: deep_navy #143270).",
    )
    parser.add_argument("--font", default=FONT_ZH_DEFAULT, help=f"Font family (default: {FONT_ZH_DEFAULT}).")
    parser.add_argument("--only-slide", type=int, help="Update/build only slide N (1-based) to protect approved slides.")
    parser.add_argument(
        "--restyle-boxes-only",
        help="Scoped restyle mode: path to existing .pptx; only updates filled white-text structural boxes.",
    )
    args = parser.parse_args()

    if args.restyle_boxes_only:
        restyle_boxes_only(Path(args.restyle_boxes_only), PALETTES[args.palette], font_name=args.font)
        return 0

    if not args.config or not args.pptx:
        parser.error("Provide --config and --pptx (or use --restyle-boxes-only <file.pptx>).")

    cfg_path = Path(args.config)
    with cfg_path.open("r", encoding="utf-8") as f:
        cfg = json.load(f)

    build_deck(
        cfg=cfg,
        base_dir=cfg_path.parent,
        out_pptx=Path(args.pptx),
        mid_pptx=Path(args.mid_pptx) if args.mid_pptx else None,
        palette_name=args.palette,
        font_name=args.font,
        only_slide=args.only_slide,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
