#!/usr/bin/env python3
"""Audit ALL entries in a BibTeX (.bib) file against live DBLP, arXiv, and OpenAlex APIs.

Checks:
  1. Existence & title match across DBLP, OpenAlex, and arXiv APIs
  2. Formal conference/journal venue upgrades for arXiv preprints
  3. Year consistency (BibTeX year vs. published venue & citation-key year)
  4. Author completeness (flags first-author mismatch & truncated 'and others' for <=15-author papers)
  5. BibTeX syntax (balanced braces, duplicate keys, missing required fields, unescaped '&')
  6. Optional cross-check against one or more .tex files for missing/unused citation keys
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import SequenceMatcher
from pathlib import Path


def extract_field(entry: str, field: str) -> str:
    pattern = re.compile(rf"\b{field}\s*=\s*", re.IGNORECASE)
    m = pattern.search(entry)
    if not m:
        return ""
    pos = m.end()
    if pos >= len(entry):
        return ""
    if entry[pos] == "{":
        depth = 0
        start = pos + 1
        for i in range(pos, len(entry)):
            if entry[i] == "{":
                depth += 1
            elif entry[i] == "}":
                depth -= 1
                if depth == 0:
                    return " ".join(entry[start:i].split())
    elif entry[pos] == '"':
        end = entry.find('"', pos + 1)
        if end != -1:
            return " ".join(entry[pos + 1 : end].split())
    else:
        m2 = re.match(r"([^,\s\}]+)", entry[pos:])
        if m2:
            return m2.group(1)
    return ""


def clean_title(t: str) -> str:
    t = re.sub(r"[\{\}]", "", t)
    t = re.sub(r"[^a-z0-9\s]", " ", t.lower())
    return " ".join(t.split())


def sim(a: str, b: str) -> float:
    return SequenceMatcher(None, clean_title(a), clean_title(b)).ratio()


def norm_last(name: str) -> str:
    name = re.sub(r"[\\\{\}\"'`~^]", "", name).strip()
    if "," in name:
        return name.split(",")[0].strip().lower()
    parts = name.split()
    return parts[-1].lower() if parts else ""


def parse_bib(path: Path) -> tuple[list[dict], list[str]]:
    txt = path.read_text(encoding="utf-8", errors="ignore")
    items: list[dict] = []
    syntax_errors: list[str] = []
    seen_keys: set[str] = set()

    for part in re.split(r"(?=@[A-Za-z]+\s*\{)", txt):
        m = re.match(r"@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,", part)
        if not m:
            continue
        etype, key = m.group(1).lower(), m.group(2)
        if etype in {"comment", "string", "preamble"}:
            continue

        if key in seen_keys:
            syntax_errors.append(f"Duplicate BibTeX key: {key}")
        seen_keys.add(key)

        depth = 0
        for ch in part:
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            if depth < 0:
                break
        if depth != 0:
            syntax_errors.append(f"{key}: unbalanced braces")

        author = extract_field(part, "author")
        title = extract_field(part, "title")
        year = extract_field(part, "year")
        venue = (
            extract_field(part, "booktitle")
            or extract_field(part, "journal")
            or extract_field(part, "howpublished")
        )

        if not author:
            syntax_errors.append(f"{key}: missing author")
        if not title:
            syntax_errors.append(f"{key}: missing title")
        if not year:
            syntax_errors.append(f"{key}: missing year")
        else:
            km = re.search(r"(19|20)\d{2}", key)
            if km and km.group(0) != year:
                syntax_errors.append(f"{key}: citation-key year ({km.group(0)}) != year ({year})")

        if etype == "inproceedings" and not extract_field(part, "booktitle"):
            syntax_errors.append(f"{key}: @inproceedings missing booktitle")
        if etype == "article" and not extract_field(part, "journal"):
            syntax_errors.append(f"{key}: @article missing journal")

        for line in part.splitlines():
            if "url" in line.lower() or "howpublished" in line.lower():
                continue
            if re.search(r"(?<!\\)&", line):
                syntax_errors.append(f"{key}: unescaped '&' in line: {line.strip()}")

        items.append(
            {
                "key": key,
                "type": etype,
                "author": author,
                "title": title,
                "venue": venue,
                "year": year,
            }
        )
    return items, syntax_errors


def fetch_json(url: str, timeout: int = 18):
    req = urllib.request.Request(
        url, headers={"User-Agent": "cs-thesis-skill-bib-audit/1.0 (mailto:audit@example.org)"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="ignore"))


def query_dblp(title: str) -> list[dict]:
    q = re.sub(r"[\{\}]", "", title)
    url = "https://dblp.org/search/publ/api?" + urllib.parse.urlencode({"q": q, "format": "json", "h": 5})
    data = fetch_json(url)
    hits = data.get("result", {}).get("hits", {}).get("hit", [])
    out = []
    for h in hits:
        info = h.get("info", {})
        t = info.get("title", "").rstrip(".")
        auth_obj = info.get("authors", {}).get("author", [])
        if isinstance(auth_obj, dict):
            auth_obj = [auth_obj]
        authors = [a.get("text", "") if isinstance(a, dict) else str(a) for a in auth_obj]
        out.append(
            {
                "source": "dblp",
                "title": t,
                "authors": authors,
                "venue": info.get("venue", ""),
                "year": str(info.get("year", "")),
                "sim": sim(title, t),
            }
        )
    return out


def query_openalex(title: str) -> list[dict]:
    q = re.sub(r"[\{\}]", "", title)
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q, "per-page": 5})
    data = fetch_json(url)
    out = []
    for w in data.get("results", []):
        t = w.get("title") or ""
        pl = w.get("primary_location") or {}
        venue = (pl.get("source") or {}).get("display_name") or ""
        best_venue = venue
        for loc in w.get("locations", []):
            s = loc.get("source") or {}
            dn = s.get("display_name") or ""
            if dn and "arxiv" not in dn.lower() and "corr" not in dn.lower() and s.get("type") in {"journal", "conference"}:
                best_venue = dn
                break
        authors = [a.get("author", {}).get("display_name", "") for a in w.get("authorships", [])]
        out.append(
            {
                "source": "openalex",
                "title": t,
                "authors": authors,
                "venue": best_venue,
                "year": str(w.get("publication_year") or ""),
                "sim": sim(title, t),
            }
        )
    return out


def query_arxiv_by_id(aid: str) -> dict | None:
    url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(aid)}"
    req = urllib.request.Request(url, headers={"User-Agent": "cs-thesis-skill-bib-audit/1.0"})
    with urllib.request.urlopen(req, timeout=18) as resp:
        root = ET.fromstring(resp.read())
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    e = root.find("a:entry", ns)
    if e is None:
        return None
    title = " ".join((e.findtext("a:title", "", ns) or "").split())
    authors = [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)]
    pub = (e.findtext("a:published", "", ns) or "")[:4]
    comment = (e.findtext("arxiv:comment", "", ns) or "").strip()
    jref = (e.findtext("arxiv:journal_ref", "", ns) or "").strip()
    return {"id": aid, "title": title, "authors": authors, "year": pub, "comment": comment, "journal_ref": jref}


def audit_entry(item: dict) -> dict:
    res = {"entry": item, "dblp": [], "openalex": [], "arxiv": None, "flags": []}

    m_aid = re.search(r"arXiv:(\d{4}\.\d{4,5})", item["venue"], re.I)
    if m_aid:
        try:
            res["arxiv"] = query_arxiv_by_id(m_aid.group(1))
        except Exception as exc:
            res["flags"].append(f"ARXIV_ERR: {exc}")

    for attempt in range(2):
        try:
            res["dblp"] = query_dblp(item["title"])
            break
        except Exception:
            if attempt == 0:
                time.sleep(0.8)

    try:
        res["openalex"] = query_openalex(item["title"])
    except Exception:
        pass

    dblp_hits = [h for h in res["dblp"] if h["sim"] >= 0.82]
    non_corr = [h for h in dblp_hits if h["venue"].upper() != "CORR"]
    best_d = non_corr[0] if non_corr else (dblp_hits[0] if dblp_hits else None)
    oa_hits = [h for h in res["openalex"] if h["sim"] >= 0.82]
    best_o = oa_hits[0] if oa_hits else None
    arx = res["arxiv"]

    if not best_d and not best_o and not arx:
        res["flags"].append("UNMATCHED: verify manually via Crossref/OpenReview/GitHub")
        return res

    if best_d and best_d["venue"].upper() != "CORR":
        if best_d["year"] and best_d["year"] != item["year"]:
            res["flags"].append(f"YEAR_MISMATCH: bib={item['year']} vs DBLP={best_d['year']} ({best_d['venue']})")
        if "arxiv" in item["venue"].lower():
            res["flags"].append(f"VENUE_UPGRADE: bib=arXiv -> DBLP='{best_d['venue']}' ({best_d['year']})")
    elif best_o and "arxiv" in item["venue"].lower() and best_o["venue"] and "arxiv" not in best_o["venue"].lower():
        res["flags"].append(f"VENUE_UPGRADE_OA: bib=arXiv -> OA='{best_o['venue']}' ({best_o['year']})")

    if arx:
        if arx["journal_ref"] or any(
            w in arx["comment"].lower()
            for w in ("iclr", "neurips", "icml", "kdd", "acl", "emnlp", "aaai", "www", "cikm", "sigir", "colm", "accepted", "published")
        ):
            res["flags"].append(f"ARXIV_VENUE_NOTE: jref='{arx['journal_ref']}' comment='{arx['comment'][:80]}'")

    bib_auths = [a.strip() for a in re.split(r"\s+and\s+", item["author"]) if a.strip() and a.strip().lower() != "others"]
    ref_auths = (best_d["authors"] if best_d else (arx["authors"] if arx else (best_o["authors"] if best_o else [])))
    if bib_auths and ref_auths:
        b1, r1 = norm_last(bib_auths[0]), norm_last(ref_auths[0])
        if b1 != r1 and b1 not in r1 and r1 not in b1:
            res["flags"].append(f"FIRST_AUTHOR: bib='{bib_auths[0]}' vs ref='{ref_auths[0]}'")
        if "and others" in item["author"].lower() and len(ref_auths) <= 15:
            res["flags"].append(f"TRUNCATED_AUTHORS: bib uses 'others' ({len(bib_auths)}+), actual={len(ref_auths)}")

    return res


def audit_related_work_prose(tex_paths: list[str]) -> list[str]:
    """Scan Related Work .tex files for doctoral prose, citation-subject, and self-promo issues."""
    issues: list[str] = []
    banned_terms = [
        ("第一人称", ["我们", "咱们", "笔者"]),
        ("口语/提示词泄露", ["不过，", "门槛", "悄然", "凭空", "温和剖析"]),
        ("AI 腔空泛词", ["颠覆性", "划时代", "赋能", "一举攻克", "痛点倒逼", "范式重构"]),
    ]
    for tp in tex_paths:
        p = Path(tp)
        txt = p.read_text(encoding="utf-8", errors="ignore")
        # Strip comments
        lines = [re.sub(r"(?<!\\)%.*$", "", ln) for ln in txt.splitlines()]
        in_summary = False
        for lineno, ln in enumerate(lines, 1):
            if re.search(r"\\section\{本章小结\}", ln):
                in_summary = True
            if "文献\\cite" in ln:
                issues.append(f"{p.name}:{lineno}: 禁止使用 '文献\\cite' 作施事主语，应改为 '<作者姓> 等人\\cite' 或方法名")
            for cat, words in banned_terms:
                for w in words:
                    if w in ln:
                        issues.append(f"{p.name}:{lineno}: 命中{cat} '{w}'")
            if not in_summary and re.search(r"(针对上述|围绕这一|为此，).*本文在第", ln):
                issues.append(f"{p.name}:{lineno}: 小节末不宜显式点明 '本文在第 X 章提出...'，建议留白由读者推断")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify all BibTeX entries against DBLP, arXiv, and OpenAlex.")
    parser.add_argument("--bib", required=True, help="Path to .bib file")
    parser.add_argument("--tex", nargs="*", default=[], help="Optional .tex file(s) to cross-check citations")
    parser.add_argument("--check-prose", action="store_true", help="Also audit .tex for doctoral prose, 文献\\cite, and subsection self-promo")
    parser.add_argument("--out", default=None, help="Optional JSON report output path")
    parser.add_argument("--workers", type=int, default=6, help="Concurrent API workers (default: 6)")
    parser.add_argument("--offline", action="store_true", help="Run syntax, prose, and .tex cross-check only (skip network APIs)")
    args = parser.parse_args()

    bib_path = Path(args.bib).resolve()
    items, syntax_errors = parse_bib(bib_path)
    bib_keys = {it["key"] for it in items}

    print(f"Parsed {len(items)} BibTeX entries from {bib_path.name}.")
    if syntax_errors:
        print(f"\n[SYNTAX ISSUES] ({len(syntax_errors)}):")
        for err in syntax_errors:
            print(f"  - {err}")
    else:
        print("[OK] Zero BibTeX syntax or key-year issues.")

    tex_missing: set[str] = set()
    if args.tex:
        cited: set[str] = set()
        for tp in args.tex:
            txt = Path(tp).read_text(encoding="utf-8", errors="ignore")
            for grp in re.findall(r"\\cite[a-z]*\{([^}]+)\}", txt):
                for k in grp.split(","):
                    if k.strip():
                        cited.add(k.strip())
        tex_missing = cited - bib_keys
        unused = bib_keys - cited
        print(f"TeX cross-check: {len(cited)} unique citations | missing={len(tex_missing)} | unused_in_bib={len(unused)}")
        if tex_missing:
            print(f"  [ERROR] Missing citation keys: {sorted(tex_missing)}")

    prose_issues: list[str] = []
    if args.check_prose and args.tex:
        prose_issues = audit_related_work_prose(args.tex)
        if prose_issues:
            print(f"\n[PROSE AUDIT ISSUES] ({len(prose_issues)}):")
            for pi in prose_issues:
                print(f"  - {pi}")
        else:
            print("[OK] Doctoral prose audit clean (0 first-person / 文献\\cite / AI-cliché / self-promo issues).")

    if args.offline:
        return 1 if (syntax_errors or tex_missing or prose_issues) else 0

    print(f"\nQuerying DBLP, arXiv, and OpenAlex for {len(items)} entries...")
    results: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(audit_entry, it): it["key"] for it in items}
        done = 0
        for fut in as_completed(futs):
            k = futs[fut]
            results[k] = fut.result()
            done += 1
            if done % 20 == 0 or done == len(items):
                print(f"  Progress: {done}/{len(items)}")

    ordered = [results[it["key"]] for it in items]
    flagged = [r for r in ordered if r["flags"]]

    print(f"\nVerification summary: {len(items) - len(flagged)} clean, {len(flagged)} flagged.")
    for r in flagged:
        e = r["entry"]
        print(f"  [{e['key']}] ({e['year']}) {e['venue'][:50]}")
        for fl in r["flags"]:
            print(f"     -> {fl}")

    if args.out:
        Path(args.out).write_text(json.dumps(ordered, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\n[SAVED] Full audit report -> {args.out}")

    return 1 if (syntax_errors or tex_missing or prose_issues) else 0


if __name__ == "__main__":
    sys.exit(main())
