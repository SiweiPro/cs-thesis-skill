# AGENTS.md — 计算机硕博毕业论文写作助手

本仓库为面向计算机相关专业硕士/博士学位论文的模块化 Skill 仓库。当用户提出毕业论文规划、定题、目录重设计、框架优化、或研究总图绘制需求时，请先加载入口技能并按阶段路由执行。

## 技能清单

| 技能 | 路径 | 用途 |
|------|------|------|
| `using-cs-thesis` | `skills/using-cs-thesis/SKILL.md` | 入口路由、阶段检查与约束门禁 |
| `thesis-brainstorming` | `skills/thesis-brainstorming/SKILL.md` | 头脑风暴：主线凝练、递进逻辑、关键科学问题与盲审防御 |
| `thesis-title` | `skills/thesis-title/SKILL.md` | 论文标题确定：字数控制、单核统摄、术语排雷与多方案评审 |
| `thesis-outline` | `skills/thesis-outline/SKILL.md` | 毕业论文框架确定：硕博差异化结构、纯三级目录、设计依据文档 |
| `thesis-overview-figure` | `skills/thesis-overview-figure/SKILL.md` | 毕业论文总图生成：三层纵轴对齐、强递进视觉、原生可编辑 `.pptx`/`.drawio` |
| `thesis-chapter-problem-figure` | `skills/thesis-chapter-problem-figure/SKILL.md` | 各章“关键问题”配图：图+词组极简表达、原论文图汉化复用、双轨可编辑 `.pptx` + `mid_results.pptx` 与哑光精准换肤 |
| `thesis-chapter-method-figure` | `skills/thesis-chapter-method-figure/SKILL.md` | 各章“方法框架”配图：三轨分型构建、中英衬线质感统一、图文并茂贡献放大、STIX 高清公式、ECMA-376 `rPr` 修复与原子保存防损坏质检 |
| `thesis-related-work` | `skills/thesis-related-work/SKILL.md` | 第2章《相关工作》与第1章任务—方法同构 `✓/✗` 双表：去“方法演进”误区、正式客观博士语体、100% 多 API 真实文献核验（`verify_bib_references.py`）与每改必编译质检 |
| `thesis-intro-writing` | `skills/thesis-intro-writing/SKILL.md` | 第1章《绪论》撰写与精调：同页着色双表、矢量 PDF 四象限递进图、三段式挑战、首现高亮与“人话”机制改写、一章一句防查重结构安排、PDF 控行质检与 Overleaf TeX Live 对标（`check_intro_quality.py`） |
| `thesis-method-writing` | `skills/thesis-method-writing/SKILL.md` | 核心方法章（`X.1` 与 `X.2`）撰写与出版级打磨：单一命名与主因聚焦（含跨章同步）、三步开篇因果与精准配引、去冗余/评估探针口径、水平通栏图 + `wraptable` 环绕表、原图缩放保真与多章无损合并、并行 `定义 X.3`、盲审级公式维度/掩码/前缀与可移植宏自检、全节“说人话”去黑话、紧凑单行表格与防掉行公式编号、防阻塞浮动与 PDF 寡尾行清零 |
| `thesis-experiment-writing` | `skills/thesis-experiment-writing/SKILL.md` | 核心方法章实验评估与小结（`X.3` 与 `X.4`）撰写、重绘与出版级质检：与 `X.2` 口径零穿帮、企业全面脱敏与公开数据集规范、多数据集统一横置 `sidewaystable`（修复 `colortbl+multirow` 遮字与 `ulem` 下划线崩溃）、`Songti SC + Times New Roman` 中文矢量数据图重绘与案例 PPTX 汉化裁边、在线实查升级基线文献、`\FloatBarrier` 锁图与全景拼图填平 `\flushbottom` 留白及两段式本章小结 |
| `thesis-conclusion-writing` | `skills/thesis-conclusion-writing/SKILL.md` | 终章《总结与展望》撰写、语体平衡与版面质检：跨章实证口径锁死（剔除已删模块与实验）、统一“本文研究…”主语并按 `X.1` 关键问题→方法→解决效果→实证闭环组织 `7.1`、建设性局限边界（杜绝自我拆台）与跨章前沿展望、3 秒看懂段首主旨句、“先去黑话→再去口语”两阶段博士书面语体精调、整页控版消溢出及 Overleaf Pull-Before-Push 局部同步与 `≤8 字` 僵尸行清零 |
| `thesis-abstract-writing` | `skills/thesis-abstract-writing/SKILL.md` | 中英文摘要撰写、去 AI 化打磨与排版质检：全书正文事实锁死、六段式严控中文 2 满页与英文 3 整页、`X.1` 关键问题前置 + 无主语统一 `针对……` 范式、任务本位克制实验验证与三拍收束段（任务方法体系→核心挑战→实验验证与理论参考）、低 AI 味防内部查重审计、局部 `\raggedbottom` 根治首页段距撕裂与冲突保护 Overleaf Git Bridge 同步验收 |

## 执行规则

1. **未完成前序确认不跳步**：未对齐研究主线和子工作盘点前，不直接生成最终目录或研究总图。
2. **严格口径一致**：生成或更新总图前，必须读取最新的 `论文标题.md` / `毕业论文框架.md`（或 `plan/thesis-overview.md`），逐字核对标题与模块名称。
3. **可编辑优先**：毕业论文总图默认使用 `scripts/generate_thesis_overview.py` 生成原生可编辑 `.pptx` 与 `.drawio`，严禁只输出带文字的静态位图。
4. **维护校验**：新增或修改任何 skill 后，运行 `python3 scripts/check_skill_integrity.py` 验证结构与引用完整性。
