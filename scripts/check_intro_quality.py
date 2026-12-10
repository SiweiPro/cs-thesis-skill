#!/usr/bin/env python3
"""Audit Chapter 1 Introduction (.tex) quality for CS Master's & PhD theses.

Checks:
  1. Structural completeness (1.1-1.5 sections, chapter opening style without clunky '在第1.X节')
  2. Formal doctoral prose & readability (first-person pronouns, AI clichés, word repetition,
     overlong jargon-heavy sentences)
  3. Method first-mention formatting in 1.3.x (bold method acronym + bold-underlined expansion letters)
  4. Visual asset hygiene (flags raster .png/.jpg embeddings where vector .pdf is recommended,
     verifies paired tables with color/symbol correspondence)
  5. Anti-plagiarism n-gram overlap checks:
     - Internal overlap: Section 1.4 vs. earlier Chapter 1 (1.1-1.3) and optional abstract .tex/.md
     - External overlap: Section 1.4 (or full Chapter 1) vs. a reference thesis introduction .tex
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FIRST_PERSON_RE = re.compile(r"(我们|咱们|笔者|本人认为)")
CLICHE_RE = re.compile(
    r"(颠覆性|划时代|极大赋能|全面赋能|一举攻克|痛点倒逼|横空出世|悄然|凭空|不过，|可以看出，|门槛)"
)
CITE_AGENT_RE = re.compile(r"(?:由|在)?文献\s*~?\\cite")
CLUNKY_SEC_REF_RE = re.compile(r"在第\s*[一二三四五六七1-7]\.[1-9]\s*节")
REPEAT_LIMIT_RE = re.compile(r"受限于[^，。；]{0,20}限制")


def strip_latex(text: str) -> str:
    """Strip common LaTeX commands and comments for prose length and n-gram checks."""
    lines = []
    for line in text.splitlines():
        line = re.sub(r"(?<!\\)%.*$", "", line)
        lines.append(line)
    s = "\n".join(lines)
    s = re.sub(r"\\begin\{table\*?\}.*?\\end\{table\*?\}", "", s, flags=re.DOTALL)
    s = re.sub(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", "", s, flags=re.DOTALL)
    s = re.sub(r"\\begin\{sidewaysfigure\*?\}.*?\\end\{sidewaysfigure\*?\}", "", s, flags=re.DOTALL)
    s = re.sub(
        r"\\(?:label|ref|cite|includegraphics|caption|newcommand|renewcommand)(?:\[[^\]]*\])?\{[^}]*\}",
        "",
        s,
    )
    s = re.sub(r"\\(textbf|underline|emph|textit)\{([^}]*)\}", r"\2", s)
    s = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", "", s)
    s = s.replace("~", "").replace("{", "").replace("}", "")
    return s


def extract_section(tex: str, sec_pattern: str) -> str:
    m = re.search(rf"\\section\{{[^}}]*{sec_pattern}[^}}]*\}}", tex)
    if not m:
        return ""
    rest = tex[m.end() :]
    nxt = re.search(r"\\section\{", rest)
    return rest[: nxt.start()] if nxt else rest


def find_ngram_overlaps(a: str, b: str, k: int, ignore_terms: set[str] | None = None) -> list[str]:
    a_clean = re.sub(r"[ \t]+", "", re.sub(r"\n+", "|", strip_latex(a)))
    b_clean = re.sub(r"[ \t]+", "", re.sub(r"\n+", "|", strip_latex(b)))
    ignore_terms = ignore_terms or set()
    hits: list[str] = []
    seen: set[str] = set()
    i = 0
    while i <= len(a_clean) - k:
        sub = a_clean[i : i + k]
        if "|" in sub:
            i += sub.index("|") + 1
            continue
        if sub in b_clean:
            end = i + k
            while end < len(a_clean) and a_clean[end] != "|" and a_clean[i : end + 1] in b_clean:
                end += 1
            span = a_clean[i:end]
            reduced = span
            for term in ignore_terms:
                reduced = reduced.replace(term, "")
            if len(reduced) >= k and span not in seen:
                seen.add(span)
                hits.append(span)
            i = end
        else:
            i += 1
    return hits


def audit_intro(
    tex_path: Path,
    abstract_path: Path | None = None,
    ref_path: Path | None = None,
    max_sentence_cjk: int = 180,
    self_ngram: int = 12,
    ref_ngram: int = 9,
) -> dict:
    raw = tex_path.read_text(encoding="utf-8", errors="ignore")
    lines = raw.splitlines()
    issues: list[dict] = []
    warnings: list[dict] = []

    def add_issue(kind: str, line_no: int | None, msg: str) -> None:
        issues.append({"kind": kind, "line": line_no, "message": msg})

    def add_warning(kind: str, line_no: int | None, msg: str) -> None:
        warnings.append({"kind": kind, "line": line_no, "message": msg})

    # 1. Section presence & chapter opening
    sec_titles = re.findall(r"\\section\{([^}]+)\}", raw)
    if len(sec_titles) < 4:
        add_warning("structure", None, f"Found only {len(sec_titles)} \\section headings; typical Chapter 1 has 5 (背景/挑战/内容/结构/小结).")

    first_sec = re.search(r"\\section\{", raw)
    chap_opening = raw[: first_sec.start()] if first_sec else ""
    if CLUNKY_SEC_REF_RE.search(chap_opening):
        add_warning("opening", 1, "Chapter opening uses clunky '在第1.X节' numbering; prefer smooth narrative roadmap.")

    # 2. Line-by-line prose & figure hygiene
    in_table_or_fig = False
    for idx, raw_line in enumerate(lines, start=1):
        line = re.sub(r"(?<!\\)%.*$", "", raw_line)
        if re.search(r"\\begin\{(table|figure|sidewaysfigure)", line):
            in_table_or_fig = True
        if re.search(r"\\end\{(table|figure|sidewaysfigure)", line):
            in_table_or_fig = False

        # Raster image warning
        img_m = re.search(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", line)
        if img_m:
            img_file = img_m.group(1)
            if re.search(r"\.(png|jpg|jpeg)$", img_file, re.IGNORECASE):
                add_warning(
                    "vector-figure",
                    idx,
                    f"Raster image '{img_file}' embedded; export PPT/Keynote figures as vector .pdf for sharp LaTeX rendering.",
                )

        if in_table_or_fig or not line.strip() or line.lstrip().startswith("\\"):
            continue

        if m := FIRST_PERSON_RE.search(line):
            add_issue("first-person", idx, f"First-person wording detected: '{m.group(0)}'")
        if m := CLICHE_RE.search(line):
            add_warning("cliche", idx, f"Colloquialism or AI-cliché detected: '{m.group(0)}'")
        if m := CITE_AGENT_RE.search(line):
            add_issue("citation-subject", idx, f"Avoid '文献\\cite' as grammatical subject: '{m.group(0)}'")
        if m := REPEAT_LIMIT_RE.search(line):
            add_warning("repetition", idx, f"Awkward repeated word '受限于…限制': '{m.group(0)}'")

        # Check overlong breathless sentences (split by 。；)
        plain = strip_latex(line)
        for clause in re.split(r"[。；]", plain):
            cjk_count = len(re.findall(r"[\u4e00-\u9fff]", clause))
            if cjk_count > max_sentence_cjk:
                snippet = clause.strip()[:45] + "..."
                add_warning(
                    "readability",
                    idx,
                    f"Overlong clause ({cjk_count} CJK chars > {max_sentence_cjk}); consider simplifying into plain steps: '{snippet}'",
                )

    # 3. Paired tables check in 1.1
    sec_bg = extract_section(raw, "背景")
    if sec_bg:
        captions = re.findall(r"\\caption(?:\[[^\]]*\])?\{([^}]+)\}", sec_bg)
        if len(captions) >= 2 and "\\cellcolor" not in sec_bg:
            add_warning("twin-tables", None, "Section 1.1 has paired tables without \\cellcolor visual correspondence.")

    # 4. Method first-mention bold+underline check in 1.3
    sec_contrib = extract_section(raw, "研究内容")
    if sec_contrib:
        subsecs = re.split(r"\\subsection\{", sec_contrib)[1:]
        for i, sub in enumerate(subsecs, start=1):
            sub_title = sub.split("}", 1)[0]
            if "\\textbf{\\underline{" not in sub:
                add_warning(
                    "method-highlight",
                    None,
                    f"1.3.{i} ({sub_title}): no '\\textbf{{\\underline{{...}}}}' acronym letter highlight found on first method mention.",
                )

    # 5. Section 1.4 anti-plagiarism & conciseness checks
    sec_struct = extract_section(raw, "结构")
    self_overlaps: list[str] = []
    ref_overlaps: list[str] = []
    struct_cjk_len = 0

    if sec_struct:
        struct_cjk_len = len(re.findall(r"[\u4e00-\u9fff]", strip_latex(sec_struct)))
        if struct_cjk_len > 750:
            add_warning(
                "structure-length",
                None,
                f"Section 1.4 (结构安排) is {struct_cjk_len} CJK chars (>750); condense to concise 1-sentence-per-chapter style to reduce repetition.",
            )

        # Internal self-overlap vs earlier Chapter 1
        m_struct = re.search(r"\\section\{[^}]*结构[^}]*\}", raw)
        earlier = raw[: m_struct.start()] if m_struct else ""
        self_overlaps = find_ngram_overlaps(sec_struct, earlier, k=self_ngram)
        if abstract_path and abstract_path.exists():
            abs_text = abstract_path.read_text(encoding="utf-8", errors="ignore")
            for ov in find_ngram_overlaps(sec_struct, abs_text, k=self_ngram):
                if ov not in self_overlaps:
                    self_overlaps.append(ov)
        for ov in self_overlaps:
            add_warning("self-overlap", None, f"Section 1.4 repeats >= {self_ngram} chars from earlier text/abstract: '{ov}'")

        # External overlap vs reference thesis
        if ref_path and ref_path.exists():
            ref_text = ref_path.read_text(encoding="utf-8", errors="ignore")
            formulaic = {"第一章为绪论", "第二章为相关工作", "本文研究内容总体结构", "研究内容总体结构"}
            ref_overlaps = find_ngram_overlaps(sec_struct, ref_text, k=ref_ngram, ignore_terms=formulaic)
            for ov in ref_overlaps:
                add_issue("ref-overlap", None, f"Section 1.4 overlaps >= {ref_ngram} chars with reference thesis: '{ov}'")

    return {
        "file": str(tex_path),
        "sections_found": sec_titles,
        "section_1_4_cjk_chars": struct_cjk_len,
        "errors": issues,
        "warnings": warnings,
        "self_overlaps": self_overlaps,
        "ref_overlaps": ref_overlaps,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Chapter 1 Introduction (.tex) prose, structure, and anti-plagiarism hygiene.")
    parser.add_argument("--tex", required=True, type=Path, help="Path to Chapter 1 .tex file (e.g. chapters/01-introduction.tex)")
    parser.add_argument("--abstract", type=Path, default=None, help="Optional Chinese abstract file for internal overlap check")
    parser.add_argument("--compare-ref", type=Path, default=None, help="Optional reference thesis Chapter 1 .tex for external plagiarism check")
    parser.add_argument("--max-clause-cjk", type=int, default=180, help="Warn on single clause exceeding N CJK chars (default: 180)")
    parser.add_argument("--self-ngram", type=int, default=12, help="Internal overlap n-gram threshold for Section 1.4 (default: 12)")
    parser.add_argument("--ref-ngram", type=int, default=9, help="External overlap n-gram threshold vs reference thesis (default: 9)")
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON report output path")
    args = parser.parse_args()

    if not args.tex.exists():
        print(f"[ERROR] File not found: {args.tex}", file=sys.stderr)
        return 2

    report = audit_intro(
        tex_path=args.tex,
        abstract_path=args.abstract,
        ref_path=args.compare_ref,
        max_sentence_cjk=args.max_clause_cjk,
        self_ngram=args.self_ngram,
        ref_ngram=args.ref_ngram,
    )

    if args.out:
        args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"=== Chapter 1 Introduction Audit: {report['file']} ===")
    print(f"Sections ({len(report['sections_found'])}): {', '.join(report['sections_found'])}")
    print(f"Section 1.4 (结构安排) length: {report['section_1_4_cjk_chars']} CJK chars")
    print(f"Errors: {len(report['errors'])} | Warnings: {len(report['warnings'])}")

    for item in report["errors"]:
        loc = f"L{item['line']}" if item["line"] else "GLOBAL"
        print(f"  [ERROR] [{item['kind']}] ({loc}) {item['message']}")
    for item in report["warnings"]:
        loc = f"L{item['line']}" if item["line"] else "GLOBAL"
        print(f"  [WARN]  [{item['kind']}] ({loc}) {item['message']}")

    if not report["errors"]:
        print("[OK] Chapter 1 audit passed with 0 errors.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
