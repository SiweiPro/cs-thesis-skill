---
name: cs-thesis-skill
description: Use when planning, structuring, titling, or diagramming a Computer Science Master's or PhD thesis (计算机相关专业硕士/博士毕业论文) — routes to thesis brainstorming, title formulation, outline architecture, and editable overview figure generation.
---

# 计算机硕博毕业论文写作助手 (CS Thesis Skill)

面向**计算机科学与技术、软件工程、人工智能、网络空间安全等计算机相关专业硕士/博士学位论文**的模块化 Agent Skill 体系。

本仓库不是泛化的句子润色提示词集合，而是围绕中文计算机学位论文**盲审防御、架构统一性、术语严谨性与可编辑学术制图**沉淀出的工程化协作流程。

## 核心原则

1. **主线先于成文**：先打通 2–4 项子工作之间的递进逻辑与第一性原理必要性，绝不做“几篇小论文生硬拼接”。
2. **盲审视角前置**：从大同行与小同行双重视角提前排雷（标题歧义、概念越界、维度错位、缺乏方法论深度）。
3. **口径全仓唯一**：论文总题目、研究内容小节标题、框架依据文档、研究总图文字四处严格锁定、零偏差同步。
4. **图表原生可编辑**：毕业论文总图与机理图优先生成原生可编辑的 `.pptx` / `.drawio` 矢量源文件，拒绝无法修改文字的纯位图和卡通化风格。

## 当前已实现技能（v0.9.0）

| 序号 | 技能名称 | 路径 | 适用阶段与核心产出 |
|------|----------|------|--------------------|
| 0 | `using-cs-thesis` | `skills/using-cs-thesis/SKILL.md` | 入口路由、阶段门禁与 Red Flags 约束 |
| 1 | `thesis-brainstorming` | `skills/thesis-brainstorming/SKILL.md` | 零散论文盘点、统一主线凝练、递增难度阶梯、双侧必要性论证、关键科学问题提炼 |
| 2 | `thesis-title` | `skills/thesis-title/SKILL.md` | 总题字数控制（≤20–23字）、单核统摄、术语排雷、大小同行审查、总分咬合测试、英文定题 |
| 3 | `thesis-outline` | `skills/thesis-outline/SKILL.md` | 硕博差异化章节结构、纯三级目录体例、全篇镜像对称、方法章紧凑四节规范、《框架设计与材料依据.md》与 LaTeX 同步 |
| 4 | `thesis-overview-figure` | `skills/thesis-overview-figure/SKILL.md` | 论文研究总图设计规范与自动化脚本（生成原生可编辑 `.pptx` + `.drawio` + 渲染自检闭环） |
| 5 | `thesis-chapter-problem-figure` | `skills/thesis-chapter-problem-figure/SKILL.md` | 各章“关键问题（X.1）”配图：图+词组极简表达、原论文图忠实汉化、双轨可编辑 `.pptx` + `mid_results.pptx`、哑光深调方框与局部精准换肤 |
| 6 | `thesis-chapter-method-figure` | `skills/thesis-chapter-method-figure/SKILL.md` | 各章“方法框架（X.2）”配图：三轨构建法、衬线学术排版统一、图文并茂贡献放大、600 DPI STIX 公式嵌图、ECMA-376 `rPr` 排序修复与原子防损坏质检 |
| 7 | `thesis-related-work` | `skills/thesis-related-work/SKILL.md` | 第2章《相关工作》撰写与第1章任务—方法同构 `✓/✗` 双表设计、正式博士语体与克制局限衔接、四源多 API 100% 真实文献核验（`verify_bib_references.py`）与编译质检闭环 |
| 8 | `thesis-intro-writing` | `skills/thesis-intro-writing/SKILL.md` | 第1章《绪论》撰写与精调：同页着色双表、矢量 PDF 四象限递进图、三段式研究现状与挑战、首现高亮与“人话”机制阐述、一章一句防查重结构安排、PDF 控行/反短尾行与 Overleaf TeX Live 对标（`check_intro_quality.py`） |
| 9 | `thesis-method-writing` | `skills/thesis-method-writing/SKILL.md` | 核心方法章（第3～6章 `X.1` 与 `X.2`）撰写与出版级打磨：单一命名与主因聚焦（含跨章同步）、开篇三步因果精准配引、去冗余/评估探针界定、水平通栏图 + `wraptable` 环绕表、原图缩放保真与多章无损合并、盲审级公式自检与“说人话”去黑话改写、单行紧凑表格与防掉行公式、PDF 寡尾行清零及 Overleaf Pull-Before-Push 验收 |
| 10 | `thesis-experiment-writing` | `skills/thesis-experiment-writing/SKILL.md` | 核心方法章实验评估与小结（`X.3` 与 `X.4`）全链路撰写与重绘：与 `X.2` 零穿帮口径、全面企业脱敏与公开数据集规范、多数据集统一横置 `sidewaystable`（修复 `colortbl+multirow` 遮字与 `ulem` 下划线报错）、`Songti SC + Times New Roman` 中文矢量数据图重绘与案例 PPTX 高精汉化、多源 API 升级基线文献、`\FloatBarrier` 锁图与拼图填平 `\flushbottom` 留白、两段式本章小结 |
| 11 | `thesis-conclusion-writing` | `skills/thesis-conclusion-writing/SKILL.md` | 终章《总结与展望》撰写、语体平衡与版面质检：以正文为唯一事实源杜绝已删旧实验/旧模块穿帮、统一“本文研究…”主语并按 `X.1` 关键问题→方法→解决效果→实证闭环组织 `7.1`、建设性不拆台 `7.2` 边界与跨章升维 `7.3` 展望、3 秒看懂段首主旨句、“先去黑话→再去口语”两阶段博士书面语体精调、整页控版防末页溢出及 Overleaf Pull-Before-Push 全页 `≤8 字` 僵尸行清零 |
| 12 | `thesis-abstract-writing` | `skills/thesis-abstract-writing/SKILL.md` | 中英文摘要凝练、去 AI 化润色与排版质检：全书正文事实口径 100% 锁死、自然六段式严控中文 2 满页与英文 3 整页、工作段“正文 `X.1` 关键问题前置 + 无主语统一 `针对……` + 任务本位克制实验（禁数据集报菜名）”四拍架构、三拍收束段（任务方法体系→核心挑战→实验验证与理论参考）、低 AI 味词典与跨章防内部查重审计、局部 `\raggedbottom` 根治首页段距拉伸与英文 `Overfull \hbox` 修复及冲突保护 Overleaf Git Bridge 同步验收 |

## 推荐协作顺序

```text
[1] thesis-brainstorming ──▶ [2] thesis-title ──▶ [3] thesis-outline ──▶ [4] thesis-overview-figure ──▶ [5] thesis-chapter-problem-figure ──▶ [6] thesis-chapter-method-figure ──▶ [7] thesis-related-work ──▶ [8] thesis-intro-writing ──▶ [9] thesis-method-writing ──▶ [10] thesis-experiment-writing ──▶ [11] thesis-conclusion-writing ──▶ [12] thesis-abstract-writing
```

每完成一个阶段，都应回写到论文项目的 `plan/` 目录（或根目录核心文档）并由用户确认后再进入下一阶段。
