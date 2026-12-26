# CLAUDE.md

This file guides AI coding agents working on or extending the `cs-thesis-skill` repository.

## Project Purpose

`cs-thesis-skill` is a modular, multi-platform Agent Skill repository tailored for **Computer Science Master's and PhD theses (计算机相关专业硕士/博士毕业论文)** in Chinese universities.

Current v0.9.0 scope covers twelve high-leverage architecture, diagramming, and full-thesis writing stages:
1. `skills/thesis-brainstorming/` — Storyline synthesis, progressive ladder design, first-principles method necessity, key scientific problems.
2. `skills/thesis-title/` — Title formulation, character budget, single-core unification, terminology hazard check, sub-chapter binding.
3. `skills/thesis-outline/` — Master's vs. PhD chapter architecture, strict 3-level TOC symmetry, design rationale documentation, LaTeX sync.
4. `skills/thesis-overview-figure/` — Editable master overview figure generation (`.pptx` + `.drawio`), visual quality rules, render verification loop.
5. `skills/thesis-chapter-problem-figure/` — Per-chapter `X.1` key-problem figure generation (main `.pptx` + editable `mid_results.pptx`), faithful source-paper figure localization, visual metaphors, and matte structural-box restyling.
6. `skills/thesis-chapter-method-figure/` — Per-chapter `X.2` core method architecture figure workflow: three-track construction, serif academic typography (`Songti SC` + `Times New Roman`), pictorial-first contribution layout, 600 DPI STIX LaTeX rendering, ECMA-376 `<a:rPr>` ordering, atomic CRC-safe saving, and lossless multi-slide merge (`scripts/method_pptx_toolkit.py`).
7. `skills/thesis-related-work/` — Chapter 2 Related Work drafting & Chapter 1 paired pure-keyword `✓/✗` task–method tables, formal impersonal doctoral prose with gentle 1–2 sentence per-subsection limitations, 100% live multi-API citation verification (`scripts/verify_bib_references.py`), and compile-after-every-edit PDF/Overleaf QA.
8. `skills/thesis-intro-writing/` — Chapter 1 Introduction drafting & polishing: same-page color-coded task–method twin tables, vector-PDF 2D complexity-progression landscape figure (`sidewaysfigure`), concise 3-paragraph challenge subsections, bold-underlined method first mentions & plain-language mechanism rewrites, anti-plagiarism 1-sentence-per-chapter roadmap, PDF line-fill/short-tail-line tuning, Overleaf TeX Live version alignment, and automated linting (`scripts/check_intro_quality.py`).
9. `skills/thesis-method-writing/` — Core method chapters (`X.1` & `X.2`) drafting & publication-grade polishing distilled across four CS PhD method chapters: single-name & core-cause pruning (with cross-chapter sync), 3-step opening causal chain with concept-anchored citations, industrial de-redundancy & evaluation-probe framing, full-width horizontal banner + `wraptable` task comparison layout, OOXML scaling-fidelity localization & SHA-256-safe multi-chapter PPTX merging, parallel `Definition X.3` formalization, 7-point blind-review math/mask/prefix/portable-macro audit, plain-language anti-jargon rewrites across `X.1–X.2.5`, compact single-line tables & flush equation numbers, PDF `<4-char` tail / page-top colon widow sweeping, and Overleaf pull-before-push QA.
10. `skills/thesis-experiment-writing/` — Core method-chapter performance evaluation (`X.3`) and chapter summary (`X.4`) workflow: strict terminology/module lock with `X.2`, full enterprise/platform anonymization with privacy footnote & neutral public-dataset framing, unified multi-dataset landscape `sidewaystable` (preventing `colortbl+multirow` header masking and `ulem` math-underline crashes), `Songti SC + Times New Roman` vector chart re-plotting with zero text collision, Case Study `.pptx` OOXML localization, live multi-API baseline citation upgrades, `\FloatBarrier` float locking, contact-sheet visual QA for `\flushbottom` stretched whitespace gaps, two-paragraph chapter summaries, and Overleaf pull-before-push sync.
11. `skills/thesis-conclusion-writing/` — Final Conclusion & Future Work chapter (`总结与展望`) workflow: ground-truth cross-chapter fact locking (eliminating pruned modules/experiments from stale outlines/abstracts), unified `"本文研究…"` framing paired with `X.1` key-problem → plain-language method → resolution → verified empirical synthesis, constructive non-self-sabotaging limitation boundaries (`7.2`) and cross-chapter frontier outlook elevation (`7.3`), 3-second-readable plain topic sentences, two-stage `"de-jargonize → de-colloquialize"` formal doctoral prose balancing, full-page spillover elimination, and Overleaf Pull-Before-Push targeted CodeMirror sync with automated `≤8-char` `.textLayer` zombie-line verification.
12. `skills/thesis-abstract-writing/` — Chinese & English dissertation abstracts (`摘要` & `Abstract`) workflow: full-dissertation ground-truth fact locking, 6-paragraph doctoral prose strictly budgeted to 2 full Chinese pages + 3 clean English pages, `X.1` key-problem-first + method-anchored openings, impersonal subject-free method phrasing with uniform formal `"针对……"` connectors, restrained task-centric experimental validation (no dataset laundry lists, baseline counts, or decimal overload), 3-beat global closing synthesis (`task-method system → core challenges → experimental validation & theoretical reference`), low-AI-flavor & cross-chapter anti-self-plagiarism auditing, locally scoped `\raggedbottom` Page-1 vertical-gap fix under `twoside` `\flushbottom`, English bold-initial `Overfull \hbox` remedies, and conflict-guarded Overleaf Git Bridge sync with `.textLayer` `dy` & `≤8-char` zombie-line verification.

Entry router: `skills/using-cs-thesis/SKILL.md`.

## How to Add a New Skill (持续维护指南)

The repository is designed to grow iteratively as thesis writing progresses (e.g., adding `thesis-intro-writing`, `thesis-method-chapter`, `thesis-experiment-analysis`, `thesis-polish`, `thesis-defense-ppt`).

When adding a new skill `<skill-name>`:
1. Create `skills/<skill-name>/SKILL.md` with valid YAML frontmatter (`name` matching folder name, concise `description` explaining trigger conditions).
2. Place deep checklists, domain rubrics, or templates under `skills/<skill-name>/references/` to keep `SKILL.md` focused and readable.
3. Register the new skill in:
   - `skills/using-cs-thesis/SKILL.md` (routing table)
   - `SKILL.md`, `AGENTS.md`, and `README.md`
4. Run validation:
   ```bash
   python3 scripts/check_skill_integrity.py
   ```
5. Update `CHANGELOG.md` and commit cleanly.

## Privacy & Generality Rule

This is a **public** repository. Never commit private unpublished thesis drafts, real advisor/peer personal names, local absolute home paths, or unpublished dataset/paper details into `skills/`, `references/`, or `templates/`. Always use anonymized, general Computer Science examples.
