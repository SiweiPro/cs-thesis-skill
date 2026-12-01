#!/usr/bin/env python3
"""Generate native editable .pptx and .drawio thesis master overview figures from JSON.

Supports 2, 3, or 4 progressive research works (suitable for both CS Master's and PhD theses).
All boxes, borders, arrows, and labels are generated as native editable vector objects.

Usage:
    python3 scripts/generate_thesis_overview.py \
        --config templates/example-phd-4works.json \
        --pptx out/thesis-overview.pptx \
        --drawio out/thesis-overview.drawio
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

# Low-saturation, refined academic palettes (up to 4 columns)
COLUMN_THEMES = [
    {
        "name": "blue",
        "fill": "#EDF4FC",
        "soft": "#F6FAFE",
        "border": "#3B74B8",
        "dark": "#1F4B80",
        "badge_bg": "#D9E8F8",
    },
    {
        "name": "teal",
        "fill": "#EBF7F4",
        "soft": "#F5FCFA",
        "border": "#238A7B",
        "dark": "#155B50",
        "badge_bg": "#D3EFE9",
    },
    {
        "name": "purple",
        "fill": "#F4EEFA",
        "soft": "#FAF7FD",
        "border": "#744CA8",
        "dark": "#4C2A78",
        "badge_bg": "#E6D9F5",
    },
    {
        "name": "amber",
        "fill": "#FDF6E7",
        "soft": "#FFFCF4",
        "border": "#C08D2B",
        "dark": "#7D5814",
        "badge_bg": "#F8E8C2",
    },
]

# Progressive academic brick-red accents for inter-column transitions
PROGRESSION_REDS = ["#C44438", "#AE473C", "#8E2C24"]

NAVY = "#243B53"
NAVY_SOFT = "#F0F4F8"
RAIL_FILL = "#F2F4F7"
RAIL_BORDER = "#CBD2D9"
TEXT_DARK = "#262626"
TEXT_MUTED = "#595959"
WHITE = "#FFFFFF"
TRANSITION_BG = "#FDF2F1"

FONT_ZH_DEFAULT = "PingFang SC"


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def validate_config(cfg: Dict[str, Any]) -> None:
    if not isinstance(cfg.get("title"), str) or not cfg["title"].strip():
        raise ValueError("Config must contain a non-empty string 'title'.")
    works = cfg.get("works")
    if not isinstance(works, list) or not (2 <= len(works) <= 4):
        raise ValueError("Config 'works' must be a list of 2, 3, or 4 items.")
    for idx, w in enumerate(works, start=1):
        for req in ("index_label", "stage_title", "challenge", "content_title", "modules"):
            if req not in w:
                raise ValueError(f"Work #{idx} missing required field '{req}'.")
        if not isinstance(w["modules"], list) or len(w["modules"]) == 0:
            raise ValueError(f"Work #{idx} 'modules' must be a non-empty list.")


def compute_layout(cfg: Dict[str, Any]) -> Dict[str, Any]:
    """Compute normalized coordinates in inches on a 13.333 x 7.5 in 16:9 canvas."""
    n = len(cfg["works"])
    slide_w, slide_h = 13.333, 7.5
    margin_x = 0.30
    rail_w = 0.56
    rail_gap = 0.14
    content_x0 = margin_x + rail_w + rail_gap
    content_w = slide_w - content_x0 - margin_x

    # Inter-column gap widens slightly for 2-3 cols, balanced for 4 cols
    col_gap = {2: 0.78, 3: 0.62, 4: 0.52}[n]
    col_w = (content_w - col_gap * (n - 1)) / n

    has_subtitle = bool(cfg.get("subtitle", "").strip())
    banner_y = 0.20
    banner_h = 0.78 if has_subtitle else 0.56

    stage_y = banner_y + banner_h + 0.14
    stage_h = 0.68

    challenge_y = stage_y + stage_h + 0.16
    challenge_h = 1.06

    content_y = challenge_y + challenge_h + 0.18
    bottom_margin = 0.24
    content_h = slide_h - content_y - bottom_margin

    cols = []
    for i in range(n):
        x = content_x0 + i * (col_w + col_gap)
        cols.append({"x": x, "w": col_w})

    return {
        "slide_w": slide_w,
        "slide_h": slide_h,
        "margin_x": margin_x,
        "rail_x": margin_x,
        "rail_w": rail_w,
        "banner_y": banner_y,
        "banner_h": banner_h,
        "stage_y": stage_y,
        "stage_h": stage_h,
        "challenge_y": challenge_y,
        "challenge_h": challenge_h,
        "content_y": content_y,
        "content_h": content_h,
        "col_gap": col_gap,
        "cols": cols,
    }


# =============================================================================
# PPTX Generator (Native Editable Shapes & Text)
# =============================================================================
def build_pptx(cfg: Dict[str, Any], out_path: Path, font_name: str = FONT_ZH_DEFAULT) -> None:
    try:
        from lxml import etree
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
        from pptx.oxml.ns import qn
        from pptx.util import Inches, Pt
    except ImportError as exc:
        raise RuntimeError(
            "python-pptx is required to generate .pptx files. Install via: pip install python-pptx"
        ) from exc

    layout = compute_layout(cfg)
    prs = Presentation()
    prs.slide_width = Inches(layout["slide_w"])
    prs.slide_height = Inches(layout["slide_h"])
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    # Clean white slide background
    bg_fill = slide.background.fill
    bg_fill.solid()
    bg_fill.fore_color.rgb = RGBColor(*hex_to_rgb(WHITE))

    def disable_shadow(shape) -> None:
        shape.shadow.inherit = False
        spPr = shape._element.spPr
        eff = spPr.find(qn("a:effectLst"))
        if eff is not None:
            spPr.remove(eff)
        etree.SubElement(spPr, qn("a:effectLst"))

    def set_run_font(run, size_pt: float, bold: bool, color_hex: str, baseline: Optional[int] = None) -> None:
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.font.bold = bold
        run.font.color.rgb = RGBColor(*hex_to_rgb(color_hex))
        rPr = run._r.get_or_add_rPr()
        if baseline is not None:
            rPr.set("baseline", str(baseline))
        for tag in ("a:latin", "a:ea", "a:cs"):
            el = rPr.find(qn(tag))
            if el is None:
                el = etree.SubElement(rPr, qn(tag))
            el.set("typeface", font_name)

    def add_formatted_runs(p, line: str, size_pt: float, bold: bool, color_hex: str) -> None:
        """Render inline _{sub} math subscripts cleanly."""
        parts = re.split(r"(_\{[^}]+\})", line)
        for part in parts:
            if not part:
                continue
            r = p.add_run()
            if part.startswith("_{") and part.endswith("}"):
                r.text = part[2:-1]
                set_run_font(r, max(6.5, size_pt * 0.76), bold, color_hex, baseline=-25000)
            else:
                r.text = part
                set_run_font(r, size_pt, bold, color_hex)

    def set_text(
        shape,
        lines: List[Tuple[str, float, bool, str]],
        align=PP_ALIGN.CENTER,
        anchor=MSO_ANCHOR.MIDDLE,
        margins=(0.06, 0.06, 0.04, 0.04),
    ) -> None:
        tf = shape.text_frame
        tf.clear()
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = Inches(margins[0])
        tf.margin_right = Inches(margins[1])
        tf.margin_top = Inches(margins[2])
        tf.margin_bottom = Inches(margins[3])
        for idx, (text, sz, bld, col) in enumerate(lines):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = align
            p.space_before = Pt(0 if idx == 0 else 2)
            p.space_after = Pt(0)
            add_formatted_runs(p, text, sz, bld, col)

    def add_box(
        x: float,
        y: float,
        w: float,
        h: float,
        fill_hex: Optional[str] = WHITE,
        border_hex: Optional[str] = None,
        border_pt: float = 1.25,
        rounded: bool = True,
        radius: float = 0.08,
    ):
        shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
        sh = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
        if rounded:
            sh.adjustments[0] = radius
        if fill_hex is not None:
            sh.fill.solid()
            sh.fill.fore_color.rgb = RGBColor(*hex_to_rgb(fill_hex))
        else:
            sh.fill.background()
        if border_hex is not None:
            sh.line.color.rgb = RGBColor(*hex_to_rgb(border_hex))
            sh.line.width = Pt(border_pt)
        else:
            sh.line.fill.background()
        disable_shadow(sh)
        return sh

    def add_arrow(x: float, y: float, w: float, h: float, direction: str, color_hex: str):
        kind = {
            "right": MSO_SHAPE.RIGHT_ARROW,
            "down": MSO_SHAPE.DOWN_ARROW,
            "chevron": MSO_SHAPE.CHEVRON,
        }[direction]
        sh = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
        sh.fill.solid()
        sh.fill.fore_color.rgb = RGBColor(*hex_to_rgb(color_hex))
        sh.line.fill.background()
        disable_shadow(sh)
        return sh

    # 1. Top Banner
    banner = add_box(
        layout["margin_x"],
        layout["banner_y"],
        layout["slide_w"] - 2 * layout["margin_x"],
        layout["banner_h"],
        fill_hex=NAVY_SOFT,
        border_hex=NAVY,
        border_pt=1.5,
        rounded=True,
        radius=0.10,
    )
    banner_lines: List[Tuple[str, float, bool, str]] = [(cfg["title"], 18.0, True, NAVY)]
    if cfg.get("subtitle", "").strip():
        banner_lines.append((cfg["subtitle"].strip(), 10.5, False, TEXT_MUTED))
    set_text(banner, banner_lines, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # 2. Left Tier Labels
    tier_labels = cfg.get("tier_labels") or {}
    rails = [
        (layout["stage_y"], layout["stage_h"], tier_labels.get("stages", "任务阶梯")),
        (layout["challenge_y"], layout["challenge_h"], tier_labels.get("challenges", "核心挑战")),
        (layout["content_y"], layout["content_h"], tier_labels.get("contents", "研究内容")),
    ]
    for ry, rh, label_txt in rails:
        rail = add_box(
            layout["rail_x"],
            ry,
            layout["rail_w"],
            rh,
            fill_hex=RAIL_FILL,
            border_hex=RAIL_BORDER,
            border_pt=1.0,
            rounded=True,
            radius=0.10,
        )
        # Group into crisp 2-char lines (e.g. 任务/阶梯, 关键/科学/问题) as real paragraphs
        chunks = [label_txt[k : k + 2] for k in range(0, len(label_txt), 2)]
        rail_lines = [(ch, 11.0 if len(label_txt) <= 4 else 10.2, True, NAVY) for ch in chunks]
        set_text(
            rail,
            rail_lines,
            align=PP_ALIGN.CENTER,
            anchor=MSO_ANCHOR.MIDDLE,
            margins=(0.02, 0.02, 0.04, 0.04),
        )

    works = cfg["works"]
    n = len(works)
    transitions = cfg.get("transitions") or []
    show_chapter = bool(cfg.get("show_chapter_badge", False))
    max_modules = max(len(w["modules"]) for w in works)

    # Font scaling by column count so 4-column PhD fits comfortably with >=10pt
    stage_sz = 12.0 if n <= 3 else 11.2
    sub_sz = 9.5
    chal_sz = 10.4 if n <= 3 else 9.8
    ctitle_sz = 11.2 if n <= 3 else 10.4
    mod_sz = 10.8 if n <= 3 else 10.0

    # Compute uniform sub-module geometry inside content cards so every row aligns horizontally
    header_pad_top = 0.10
    badge_h = 0.30
    ctitle_y_rel = header_pad_top + badge_h + 0.06
    ctitle_h = 0.62
    has_any_outcome = any(bool(w.get("outcome_tag", "").strip()) for w in works)
    outcome_h = 0.32 if has_any_outcome else 0.0
    outcome_pad = 0.10 if has_any_outcome else 0.0
    mods_top_rel = ctitle_y_rel + ctitle_h + 0.12
    mods_bottom_pad = 0.12 + outcome_h + outcome_pad
    mods_avail_h = layout["content_h"] - mods_top_rel - mods_bottom_pad
    arrow_slot_h = 0.20
    mod_card_h = (mods_avail_h - arrow_slot_h * (max_modules - 1)) / max_modules

    # 3. Draw Columns
    for i, work in enumerate(works):
        theme = COLUMN_THEMES[i % len(COLUMN_THEMES)]
        cx = layout["cols"][i]["x"]
        cw = layout["cols"][i]["w"]

        # Tier 1: Stage Capsule (unified solid border + light fill)
        st_box = add_box(
            cx,
            layout["stage_y"],
            cw,
            layout["stage_h"],
            fill_hex=theme["fill"],
            border_hex=theme["border"],
            border_pt=1.5,
            rounded=True,
            radius=0.22,
        )
        st_lines: List[Tuple[str, float, bool, str]] = [(work["stage_title"], stage_sz, True, theme["dark"])]
        if work.get("stage_sub", "").strip():
            st_lines.append((work["stage_sub"].strip(), sub_sz, False, TEXT_MUTED))
        set_text(st_box, st_lines, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

        # Tier 2: Core Challenge / Scientific Problem Card
        ch_box = add_box(
            cx,
            layout["challenge_y"],
            cw,
            layout["challenge_h"],
            fill_hex=WHITE,
            border_hex=theme["border"],
            border_pt=1.25,
            rounded=True,
            radius=0.08,
        )
        # Subtle left accent strip inside challenge card (inset cleanly from rounded corner)
        add_box(
            cx + 0.06,
            layout["challenge_y"] + 0.12,
            0.055,
            layout["challenge_h"] - 0.24,
            fill_hex=theme["border"],
            border_hex=None,
            rounded=True,
            radius=0.45,
        )
        set_text(
            ch_box,
            [(work["challenge"], chal_sz, False, TEXT_DARK)],
            align=PP_ALIGN.LEFT,
            anchor=MSO_ANCHOR.MIDDLE,
            margins=(0.18, 0.14, 0.06, 0.06),
        )

        # Tier 3: Research Content Outer Column Card
        add_box(
            cx,
            layout["content_y"],
            cw,
            layout["content_h"],
            fill_hex=theme["soft"],
            border_hex=theme["border"],
            border_pt=1.5,
            rounded=True,
            radius=0.04,
        )

        # Research Content Index Header Pill (prominent)
        idx_text = work["index_label"]
        if show_chapter and work.get("chapter_tag"):
            idx_text = f"{idx_text} · {work['chapter_tag']}"
        badge = add_box(
            cx + 0.12,
            layout["content_y"] + header_pad_top,
            cw - 0.24,
            badge_h,
            fill_hex=theme["badge_bg"],
            border_hex=theme["border"],
            border_pt=0.9,
            rounded=True,
            radius=0.25,
        )
        set_text(badge, [(idx_text, 11.5, True, theme["dark"])], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

        # Content Title (exact wording from TOC)
        ct_box = slide.shapes.add_textbox(
            Inches(cx + 0.08),
            Inches(layout["content_y"] + ctitle_y_rel),
            Inches(cw - 0.16),
            Inches(ctitle_h),
        )
        set_text(
            ct_box,
            [(work["content_title"], ctitle_sz, True, TEXT_DARK)],
            align=PP_ALIGN.CENTER,
            anchor=MSO_ANCHOR.MIDDLE,
            margins=(0.04, 0.04, 0.02, 0.02),
        )

        # Sub-module white cards + downward arrows
        modules = work["modules"]
        for m_idx, mod_txt in enumerate(modules):
            my = layout["content_y"] + mods_top_rel + m_idx * (mod_card_h + arrow_slot_h)
            m_card = add_box(
                cx + 0.12,
                my,
                cw - 0.24,
                mod_card_h,
                fill_hex=WHITE,
                border_hex=theme["border"],
                border_pt=1.0,
                rounded=True,
                radius=0.10,
            )
            set_text(
                m_card,
                [(mod_txt, mod_sz, False, TEXT_DARK)],
                align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.MIDDLE,
                margins=(0.08, 0.08, 0.04, 0.04),
            )
            if m_idx < len(modules) - 1:
                aw, ah = 0.20, 0.12
                ax = cx + (cw - aw) / 2.0
                ay = my + mod_card_h + (arrow_slot_h - ah) / 2.0
                add_arrow(ax, ay, aw, ah, "down", theme["border"])

        # Optional bottom outcome pill
        if has_any_outcome and work.get("outcome_tag", "").strip():
            oy = layout["content_y"] + layout["content_h"] - outcome_h - 0.10
            o_pill = add_box(
                cx + 0.18,
                oy,
                cw - 0.36,
                outcome_h,
                fill_hex=theme["fill"],
                border_hex=theme["border"],
                border_pt=0.9,
                rounded=True,
                radius=0.30,
            )
            set_text(
                o_pill,
                [(work["outcome_tag"].strip(), 9.8, True, theme["dark"])],
                align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.MIDDLE,
            )

    # 4. Draw Prominent Progressive Red Connectors Between Columns
    gap = layout["col_gap"]
    for i in range(n - 1):
        red = PROGRESSION_REDS[min(i, len(PROGRESSION_REDS) - 1)]
        gx = layout["cols"][i]["x"] + layout["cols"][i]["w"]
        tr = transitions[i] if i < len(transitions) else {}

        # Tier 1 bold red progression arrow
        aw1 = min(0.30, gap * 0.68)
        ah1 = 0.22
        add_arrow(gx + (gap - aw1) / 2.0, layout["stage_y"] + (layout["stage_h"] - ah1) / 2.0, aw1, ah1, "right", red)

        # Tier 2 red chevron progression cue
        aw2 = min(0.24, gap * 0.56)
        ah2 = 0.22
        add_arrow(
            gx + (gap - aw2) / 2.0,
            layout["challenge_y"] + (layout["challenge_h"] - ah2) / 2.0,
            aw2,
            ah2,
            "chevron",
            red,
        )

        # Tier 3 prominent progression bridge (clean 2x2 badge above bold red arrow)
        center_y = layout["content_y"] + layout["content_h"] * 0.56
        arrow_w = min(0.32, gap * 0.66)
        arrow_h = 0.24
        add_arrow(gx + (gap - arrow_w) / 2.0, center_y - arrow_h / 2.0, arrow_w, arrow_h, "right", red)

        note = tr.get("arrow_note", "").strip()
        from_l = tr.get("from_label", "").strip()
        to_l = tr.get("to_label", "").strip()
        if note:
            note_chunks = [note[k : k + 2] for k in range(0, len(note), 2)] if len(note) == 4 else [note]
            pill_w = gap - 0.06
            pill_h = 0.48 if len(note_chunks) >= 2 else 0.32
            pill_y = center_y - arrow_h / 2.0 - pill_h - 0.10
            pill = add_box(
                gx + 0.03,
                pill_y,
                pill_w,
                pill_h,
                fill_hex=TRANSITION_BG,
                border_hex=red,
                border_pt=1.1,
                rounded=True,
                radius=0.14,
            )
            set_text(
                pill,
                [(c, 9.2, True, red) for c in note_chunks],
                align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.MIDDLE,
                margins=(0.02, 0.02, 0.02, 0.02),
            )
        if from_l and to_l:
            sub_h = 0.58
            sub_y = center_y + arrow_h / 2.0 + 0.08
            sub_box = slide.shapes.add_textbox(
                Inches(gx + 0.01),
                Inches(sub_y),
                Inches(gap - 0.02),
                Inches(sub_h),
            )
            set_text(
                sub_box,
                [
                    (from_l, 7.8 if n == 4 else 8.6, False, red),
                    ("↓", 7.8, True, red),
                    (to_l, 7.8 if n == 4 else 8.6, False, red),
                ],
                align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.TOP,
                margins=(0.0, 0.0, 0.0, 0.0),
            )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))


# =============================================================================
# Draw.io XML Generator (Zero External Dependencies, Crisp Vector Export)
# =============================================================================
def build_drawio(cfg: Dict[str, Any], out_path: Path, font_name: str = FONT_ZH_DEFAULT) -> None:
    layout = compute_layout(cfg)
    scale = 120.0  # 13.333 in * 120 = 1600 px, 7.5 in * 120 = 900 px

    def px(val_in: float) -> str:
        return str(round(val_in * scale, 1))

    mxfile = ET.Element("mxfile", host="app.diagrams.net", type="device")
    diagram = ET.SubElement(mxfile, "diagram", id="thesis-overview", name="Thesis Overview")
    model = ET.SubElement(
        diagram,
        "mxGraphModel",
        dx="1600",
        dy="900",
        grid="1",
        gridSize="10",
        guides="1",
        tooltips="1",
        connect="1",
        arrows="1",
        fold="1",
        page="1",
        pageScale="1",
        pageWidth=str(int(round(layout["slide_w"] * scale))),
        pageHeight=str(int(round(layout["slide_h"] * scale))),
        background=WHITE,
    )
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")

    cell_counter = [2]

    def next_id() -> str:
        cid = str(cell_counter[0])
        cell_counter[0] += 1
        return cid

    def add_vertex(
        value: str,
        x: float,
        y: float,
        w: float,
        h: float,
        style: str,
    ) -> str:
        cid = next_id()
        cell = ET.SubElement(root, "mxCell", id=cid, value=value, style=style, vertex="1", parent="1")
        ET.SubElement(
            cell,
            "mxGeometry",
            x=px(x),
            y=px(y),
            width=px(w),
            height=px(h),
            **{"as": "geometry"},
        )
        return cid

    def add_edge(src: str, dst: str, color_hex: str, stroke_w: float = 2.0) -> str:
        cid = next_id()
        style = (
            f"edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
            f"strokeColor={color_hex};strokeWidth={stroke_w};endArrow=block;endFill=1;endSize=7;"
        )
        cell = ET.SubElement(root, "mxCell", id=cid, value="", style=style, edge="1", parent="1", source=src, target=dst)
        ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
        return cid

    def fmt_html(text: str) -> str:
        # Convert _{sub} into <sub>sub</sub> for Draw.io HTML labels
        escaped = html.escape(text)
        return re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", escaped)

    # 1. Top Banner
    title_html = f"<b style='font-size:21px;color:{NAVY}'>{fmt_html(cfg['title'])}</b>"
    if cfg.get("subtitle", "").strip():
        title_html += f"<br/><span style='font-size:13px;color:{TEXT_MUTED}'>{fmt_html(cfg['subtitle'].strip())}</span>"
    add_vertex(
        title_html,
        layout["margin_x"],
        layout["banner_y"],
        layout["slide_w"] - 2 * layout["margin_x"],
        layout["banner_h"],
        f"rounded=1;whiteSpace=wrap;html=1;fillColor={NAVY_SOFT};strokeColor={NAVY};strokeWidth=2;"
        f"fontFamily={font_name};align=center;verticalAlign=middle;arcSize=12;",
    )

    # 2. Left Tier Rails
    tier_labels = cfg.get("tier_labels") or {}
    rails = [
        (layout["stage_y"], layout["stage_h"], tier_labels.get("stages", "任务阶梯")),
        (layout["challenge_y"], layout["challenge_h"], tier_labels.get("challenges", "核心挑战")),
        (layout["content_y"], layout["content_h"], tier_labels.get("contents", "研究内容")),
    ]
    for ry, rh, label_txt in rails:
        chunks = [fmt_html(label_txt[k : k + 2]) for k in range(0, len(label_txt), 2)]
        stacked = "<br/>".join(chunks)
        add_vertex(
            f"<b style='font-size:14px;color:{NAVY}'>{stacked}</b>",
            layout["rail_x"],
            ry,
            layout["rail_w"],
            rh,
            f"rounded=1;whiteSpace=wrap;html=1;fillColor={RAIL_FILL};strokeColor={RAIL_BORDER};strokeWidth=1.5;"
            f"fontFamily={font_name};align=center;verticalAlign=middle;arcSize=10;",
        )

    works = cfg["works"]
    n = len(works)
    transitions = cfg.get("transitions") or []
    show_chapter = bool(cfg.get("show_chapter_badge", False))
    max_modules = max(len(w["modules"]) for w in works)

    header_pad_top = 0.10
    badge_h = 0.30
    ctitle_y_rel = header_pad_top + badge_h + 0.06
    ctitle_h = 0.62
    has_any_outcome = any(bool(w.get("outcome_tag", "").strip()) for w in works)
    outcome_h = 0.32 if has_any_outcome else 0.0
    outcome_pad = 0.10 if has_any_outcome else 0.0
    mods_top_rel = ctitle_y_rel + ctitle_h + 0.12
    mods_bottom_pad = 0.12 + outcome_h + outcome_pad
    mods_avail_h = layout["content_h"] - mods_top_rel - mods_bottom_pad
    arrow_slot_h = 0.20
    mod_card_h = (mods_avail_h - arrow_slot_h * (max_modules - 1)) / max_modules

    stage_ids: List[str] = []
    challenge_ids: List[str] = []

    for i, work in enumerate(works):
        theme = COLUMN_THEMES[i % len(COLUMN_THEMES)]
        cx = layout["cols"][i]["x"]
        cw = layout["cols"][i]["w"]

        # Tier 1 Stage
        st_html = f"<b style='font-size:14px;color:{theme['dark']}'>{fmt_html(work['stage_title'])}</b>"
        if work.get("stage_sub", "").strip():
            st_html += f"<br/><span style='font-size:11px;color:{TEXT_MUTED}'>{fmt_html(work['stage_sub'].strip())}</span>"
        sid = add_vertex(
            st_html,
            cx,
            layout["stage_y"],
            cw,
            layout["stage_h"],
            f"rounded=1;whiteSpace=wrap;html=1;fillColor={theme['fill']};strokeColor={theme['border']};"
            f"strokeWidth=2;fontFamily={font_name};align=center;verticalAlign=middle;arcSize=24;",
        )
        stage_ids.append(sid)

        # Tier 2 Challenge
        cid = add_vertex(
            f"<span style='font-size:12.5px;color:{TEXT_DARK}'>{fmt_html(work['challenge'])}</span>",
            cx,
            layout["challenge_y"],
            cw,
            layout["challenge_h"],
            f"rounded=1;whiteSpace=wrap;html=1;fillColor={WHITE};strokeColor={theme['border']};"
            f"strokeWidth=1.5;fontFamily={font_name};align=left;verticalAlign=middle;spacingLeft=12;spacingRight=8;arcSize=10;",
        )
        challenge_ids.append(cid)

        # Tier 3 Outer Content Box
        add_vertex(
            "",
            cx,
            layout["content_y"],
            cw,
            layout["content_h"],
            f"rounded=1;whiteSpace=wrap;html=1;fillColor={theme['soft']};strokeColor={theme['border']};"
            f"strokeWidth=2;arcSize=4;",
        )

        idx_text = work["index_label"]
        if show_chapter and work.get("chapter_tag"):
            idx_text = f"{idx_text} · {work['chapter_tag']}"
        add_vertex(
            f"<b style='font-size:14px;color:{theme['dark']}'>{fmt_html(idx_text)}</b>",
            cx + 0.12,
            layout["content_y"] + header_pad_top,
            cw - 0.24,
            badge_h,
            f"rounded=1;whiteSpace=wrap;html=1;fillColor={theme['badge_bg']};strokeColor={theme['border']};"
            f"strokeWidth=1.2;fontFamily={font_name};align=center;verticalAlign=middle;arcSize=24;",
        )

        add_vertex(
            f"<b style='font-size:13px;color:{TEXT_DARK}'>{fmt_html(work['content_title'])}</b>",
            cx + 0.08,
            layout["content_y"] + ctitle_y_rel,
            cw - 0.16,
            ctitle_h,
            f"text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;align=center;verticalAlign=middle;"
            f"fontFamily={font_name};",
        )

        mod_ids: List[str] = []
        for m_idx, mod_txt in enumerate(work["modules"]):
            my = layout["content_y"] + mods_top_rel + m_idx * (mod_card_h + arrow_slot_h)
            mid = add_vertex(
                f"<span style='font-size:12.5px;color:{TEXT_DARK}'>{fmt_html(mod_txt)}</span>",
                cx + 0.12,
                my,
                cw - 0.24,
                mod_card_h,
                f"rounded=1;whiteSpace=wrap;html=1;fillColor={WHITE};strokeColor={theme['border']};"
                f"strokeWidth=1.25;fontFamily={font_name};align=center;verticalAlign=middle;spacingLeft=6;spacingRight=6;arcSize=12;",
            )
            mod_ids.append(mid)
        for m_idx in range(len(mod_ids) - 1):
            add_edge(mod_ids[m_idx], mod_ids[m_idx + 1], theme["border"], stroke_w=1.8)

        if has_any_outcome and work.get("outcome_tag", "").strip():
            oy = layout["content_y"] + layout["content_h"] - outcome_h - 0.10
            add_vertex(
                f"<b style='font-size:12px;color:{theme['dark']}'>{fmt_html(work['outcome_tag'].strip())}</b>",
                cx + 0.18,
                oy,
                cw - 0.36,
                outcome_h,
                f"rounded=1;whiteSpace=wrap;html=1;fillColor={theme['fill']};strokeColor={theme['border']};"
                f"strokeWidth=1.2;fontFamily={font_name};align=center;verticalAlign=middle;arcSize=30;",
            )

    # Inter-column progressive red arrows & labels
    gap = layout["col_gap"]
    for i in range(n - 1):
        red = PROGRESSION_REDS[min(i, len(PROGRESSION_REDS) - 1)]
        add_edge(stage_ids[i], stage_ids[i + 1], red, stroke_w=3.0)
        add_edge(challenge_ids[i], challenge_ids[i + 1], red, stroke_w=2.4)

        gx = layout["cols"][i]["x"] + layout["cols"][i]["w"]
        center_y = layout["content_y"] + layout["content_h"] * 0.56
        tr = transitions[i] if i < len(transitions) else {}

        # Bold red arrow block between content columns
        add_vertex(
            "",
            gx + gap * 0.17,
            center_y - 0.12,
            gap * 0.66,
            0.24,
            f"shape=flexArrow;endArrow=classic;html=1;fillColor={red};strokeColor={red};width=10;endSize=5;",
        )

        note = tr.get("arrow_note", "").strip()
        from_l = tr.get("from_label", "").strip()
        to_l = tr.get("to_label", "").strip()
        if note:
            note_chunks = [fmt_html(note[k : k + 2]) for k in range(0, len(note), 2)] if len(note) == 4 else [fmt_html(note)]
            pill_h = 0.48 if len(note_chunks) >= 2 else 0.32
            add_vertex(
                f"<b style='font-size:11px;color:{red}'>{'<br/>'.join(note_chunks)}</b>",
                gx + 0.03,
                center_y - 0.12 - pill_h - 0.10,
                gap - 0.06,
                pill_h,
                f"rounded=1;whiteSpace=wrap;html=1;fillColor={TRANSITION_BG};strokeColor={red};"
                f"strokeWidth=1.4;fontFamily={font_name};align=center;verticalAlign=middle;arcSize=16;",
            )
        if from_l and to_l:
            add_vertex(
                f"<span style='font-size:9.5px;color:{red}'>{fmt_html(from_l)}<br/><b>↓</b><br/>{fmt_html(to_l)}</span>",
                gx + 0.01,
                center_y + 0.12 + 0.08,
                gap - 0.02,
                0.58,
                f"text;html=1;strokeColor=none;fillColor=none;whiteSpace=wrap;align=center;verticalAlign=top;"
                f"fontFamily={font_name};",
            )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    tree = ET.ElementTree(mxfile)
    ET.indent(tree, space="  ")
    tree.write(str(out_path), encoding="utf-8", xml_declaration=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate native editable .pptx and .drawio CS thesis master overview figures."
    )
    parser.add_argument("--config", required=True, help="Path to thesis overview JSON config.")
    parser.add_argument("--pptx", help="Output path for native editable .pptx file.")
    parser.add_argument("--drawio", help="Output path for native editable .drawio XML file.")
    parser.add_argument("--font", default=FONT_ZH_DEFAULT, help=f"Primary font family (default: {FONT_ZH_DEFAULT}).")
    args = parser.parse_args()

    if not args.pptx and not args.drawio:
        parser.error("Provide at least one of --pptx or --drawio.")

    cfg_path = Path(args.config)
    with cfg_path.open("r", encoding="utf-8") as f:
        cfg = json.load(f)
    validate_config(cfg)

    if args.pptx:
        out_pptx = Path(args.pptx)
        build_pptx(cfg, out_pptx, font_name=args.font)
        print(f"[OK] Generated editable PPTX:   {out_pptx}")

    if args.drawio:
        out_drawio = Path(args.drawio)
        build_drawio(cfg, out_drawio, font_name=args.font)
        print(f"[OK] Generated editable Drawio: {out_drawio}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
