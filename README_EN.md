# CS Thesis Skill (`cs-thesis-skill`)

> 📄 中文版说明: [README.md](README.md)

A modular, multi-platform Agent Skill repository built specifically for **Computer Science Master's and PhD theses** (计算机相关专业硕士/博士毕业论文).

### ✍️ Why I Built This (Battle-Tested in Live PhD Thesis Writing)

I am currently writing my own CS PhD dissertation—synthesizing several papers from my PhD into a single coherent thesis. Along the way, I realized that having published papers does not automatically make dissertation writing smooth: weaving disparate papers into a blind-review-proof storyline, drawing natively editable vector diagrams, verifying every citation, and turning stiff AI-style phrasing into clear doctoral prose are all real pain points.

So instead of keeping my workflow private, I packaged **the exact process I use to coach my coding/writing agent through my own dissertation** into reusable skills:

- **Battle-tested, not theoretical prompts**: Every workflow, quality gate, and Python script in this repo has been refined through real drafting, figure iteration, LaTeX compilation, and Overleaf polishing on my own thesis.
- **Continuously updated as I write**: Each time I finish a chapter and iron out new pitfalls, the verified workflow gets distilled and pushed here (currently **v0.9.0**, covering top-level planning, all key figures, Chapters 1–2, all four core method sections (`X.1` & `X.2`), all four chapters' experiment evaluation & summaries (`X.3` & `X.4`), the final Conclusion & Future Work chapter, and **Chinese & English Abstract drafting, de-AI polishing, and layout QA**—completing the full end-to-end dissertation writing loop from abstract to conclusion; blind-review simulation and defense prep are next).

If you're writing a CS Master's or PhD thesis, I hope these battle-tested skills save you hours of trial and error. **If you find this repo helpful, please consider leaving a Star ⭐ to follow along with upcoming chapters!**

## Current Skills (v0.9.0)

| Skill | Path | Purpose |
|---|---|---|
| `using-cs-thesis` | `skills/using-cs-thesis/` | Entry router, stage detection, and anti-shortcut quality gates |
| `thesis-brainstorming` | `skills/thesis-brainstorming/` | Inventory 2–4 works, build an assumption-relaxation progression ladder, construct first-principles method necessity proofs, and distill key scientific problems |
| `thesis-title` | `skills/thesis-title/` | Concise Chinese/English title formulation (≤20–23 Chinese chars), single-core unification, big-field/small-field terminology hazard audit, and parallel chapter-binding verification |
| `thesis-outline` | `skills/thesis-outline/` | Adaptive Master's (5–6 ch.) / PhD (6–7 ch.) pure 3-level TOC templates, symmetric mirroring checks, design rationale documentation, and LaTeX sync |
| `thesis-overview-figure` | `skills/thesis-overview-figure/` | Editable-first academic master overview figure workflow with `scripts/generate_thesis_overview.py` outputting both native `.pptx` and `.drawio` vector files |
| `thesis-chapter-problem-figure` | `skills/thesis-chapter-problem-figure/` | Per-chapter `X.1` key-problem figure workflow: picture+phrase minimalism, faithful Chinese localization of source paper figures, dual editable outputs (main `.pptx` + `mid_results.pptx`), matte deep-navy box restyling, and `--only-slide` safe updates |
| `thesis-chapter-method-figure` | `skills/thesis-chapter-method-figure/` | Per-chapter `X.2` core method architecture diagram workflow: three-track construction, unified serif academic typography (`Songti SC` + `Times New Roman`), pictorial-first contribution layout, 600 DPI STIX LaTeX rendering, strict ECMA-376 `<a:rPr>` ordering, atomic CRC-safe saving, and lossless multi-slide merge (`scripts/method_pptx_toolkit.py`) |
| `thesis-related-work` | `skills/thesis-related-work/` | Chapter 2 Related Work drafting & Chapter 1 paired pure-keyword `✓/✗` task–method tables, formal impersonal doctoral prose with gentle 1–2 sentence limitations per subsection, live multi-API citation verification (`scripts/verify_bib_references.py` via DBLP/arXiv/OpenAlex), and compile-after-every-edit PDF/Overleaf QA |
| `thesis-intro-writing` | `skills/thesis-intro-writing/` | Chapter 1 Introduction drafting & polishing: same-page color-coded task–method twin tables, native vector-PDF 2D complexity-progression landscape figure (`sidewaysfigure`), concise 3-paragraph challenge subsections, bold-underlined method first mentions & plain-language mechanism rewrites, anti-plagiarism 1-sentence-per-chapter roadmap, PDF line-fill/short-tail-line tuning, Overleaf TeX Live version alignment, and automated linting (`scripts/check_intro_quality.py`) |
| `thesis-method-writing` | `skills/thesis-method-writing/` | Core method chapters (`X.1` & `X.2`) drafting & publication-grade polishing distilled across four CS PhD method chapters: single-name & core-cause pruning (with cross-chapter sync), 3-step opening causal chain with concept-anchored citations, industrial de-redundancy & evaluation-probe boundaries, full-width horizontal banner + `wraptable` task comparison layout (no chapter-number labels or parenthetical clutter), OOXML scaling-fidelity localization & SHA-256-safe multi-chapter PPTX merging, parallel `Definition X.3` formalization, 7-point blind-review math/mask/prefix/portable-macro audit, plain-language anti-jargon rewrites across `X.1–X.2.5`, compact single-line tables & flush equation numbers, PDF `<4-char` tail / page-top colon widow sweeping, and Overleaf pull-before-push QA |
| `thesis-experiment-writing` | `skills/thesis-experiment-writing/` | Core method-chapter performance evaluation (`X.3`) and chapter summary (`X.4`) workflow: strict terminology (`子训练任务`, `评测数据集` vs. `评估指标`) & unreproducible-task cleanup with `X.2`, enterprise anonymization & neutral public-dataset framing, publication-grade main-table templates (landscape `sidewaystable`, thin-gray grouped-backbone table, upright portrait full-width-banner table avoiding `>20`-row `sidewaystable` height clipping, clean Chinese headers with caption-expanded column acronyms, `[t!]` text-sharing layout avoiding isolated half-empty float pages, and `colortbl+multirow`/`ulem` immunity), twin (`Template D`) and full-page long-horizon trace (`Template E`, narrow `0.16` commentary / wide `0.68` `<think>` reasoning, baseline-fail vs. ours-pass framing, missing-glyph sanitization) Case Study templates, faithful source-style `Songti SC + Times New Roman` vector chart re-plotting (backbone-paired robustness colors, 4-bar solid ablation charts without dashed clutter when only two single-module ablations exist, symmetric centered chunky ablation bars, draft watermark stripping, `matplotlib 3.7` CJK fallback, standalone modifiable Python archive), dual-view Case Study (`2×2` diagnostics + Keynote `.pptx` export), thesis-wide em-dash elimination & plain-Chinese prose clinics (anti-jargon, anti-blogism, full-range conclusion-first framing, offline quality-threshold contrast, de-jargonized ablation / Case Study / `X.4` summaries), full-page `waitForFunction` `≤8-char` zombie-line sweeping, and hardened Overleaf sync (live screenshot QA, root-only `main.bib` cache-clear, non-directory upload selector) |
| `thesis-conclusion-writing` | `skills/thesis-conclusion-writing/` | Final Conclusion & Future Work chapter (`总结与展望`) workflow: ground-truth cross-chapter fact locking (eliminating pruned modules/experiments from stale outlines/abstracts), unified `"本文研究…"` framing paired with `X.1` key-problem → plain-language method → resolution → verified empirical synthesis, constructive non-self-sabotaging limitation boundaries (`7.2`) and cross-chapter frontier outlook elevation (`7.3`), 3-second-readable plain topic sentences, two-stage `"de-jargonize → de-colloquialize"` formal doctoral prose balancing, full-page spillover elimination, and Overleaf Pull-Before-Push targeted CodeMirror sync with automated `≤8-char` `.textLayer` zombie-line sweeping |
| `thesis-abstract-writing` | `skills/thesis-abstract-writing/` | Chinese & English dissertation abstracts (`摘要` & `Abstract`) workflow: full-dissertation ground-truth fact locking, 6-paragraph doctoral prose strictly budgeted to 2 full Chinese pages + 3 clean English pages, `X.1` key-problem-first + method-anchored openings, impersonal subject-free method phrasing with uniform formal `"针对……"` connectors (avoiding colloquial transitions), restrained task-centric experimental closings (zero dataset laundry lists, baseline counts, or decimal overload), 3-beat global closing synthesis (`task-method system → core challenges → experimental validation & theoretical reference`), low-AI-flavor & cross-chapter `≥15-char` anti-self-plagiarism auditing, locally scoped `\raggedbottom` Page-1 vertical-gap fix under `twoside` `\flushbottom`, English bold-initial `Overfull \hbox` fixes, and conflict-guarded Overleaf Git Bridge sync with `.textLayer` `dy` & `≤8-char` zombie-line verification |

## Quick Start

```bash
git clone https://github.com/SiweiPro/cs-thesis-skill.git ~/.agents/repos/cs-thesis-skill

# Generate sample PhD (4-work) editable overview diagram
pip install python-pptx
python3 ~/.agents/repos/cs-thesis-skill/scripts/generate_thesis_overview.py \
  --config ~/.agents/repos/cs-thesis-skill/templates/example-phd-4works.json \
  --pptx out/phd-overview.pptx \
  --drawio out/phd-overview.drawio

# Run repository integrity check
python3 ~/.agents/repos/cs-thesis-skill/scripts/check_skill_integrity.py
```

## Generated Overview Diagram Examples (100% Native Editable `.pptx` / `.drawio`)

![PhD 4-work overview example](img/example-phd-overview.png)

![Master 3-work overview example](img/example-master-overview.png)

## Generated Per-Chapter Key-Problem Figure Examples (v0.2.0)

![Chapter key-problem 2x3 matrix example](img/example-chapter-problem-2x3.png)

![Chapter key-problem 3-column flow example](img/example-chapter-problem-3col.png)

## Generated Per-Chapter Method Architecture Figure Example (v0.3.0)

![Chapter method architecture example](img/example-chapter-method.png)

## Roadmap

Built iteratively alongside active CS PhD thesis writing. Completed through **v0.9.0** (planning, figures, Chapters 1–2, all four core method sections, all four chapters' experiment evaluation & summaries, the final Conclusion & Future Work chapter, and Chinese & English Abstract drafting, de-AI polishing, and Overleaf Git Bridge layout QA). Planned next module: blind-review Q&A simulation & defense prep (`v1.0.0`).

## Acknowledgements

Architecture and multi-platform skill conventions are inspired by [Norman-bury/research-writing-skill](https://github.com/Norman-bury/research-writing-skill).

## License

[MIT](LICENSE)
