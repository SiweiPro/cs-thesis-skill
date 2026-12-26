---
name: thesis-abstract-writing
description: Use when drafting, rewriting, polishing, or syncing the Chinese and English abstracts (摘要 and Abstract) of a Computer Science Master's or PhD thesis — covers cross-chapter ground-truth fact locking (eliminating pruned modules, stale method names, and dropped experiments), 6-paragraph doctoral flow with strict page budgeting (2 full Chinese pages + 3 clean English pages), X.1 key-problem-first and method-anchored work openings, impersonal subject-free method phrasing with uniform formal '针对……' connectors, restrained task-centric experimental validation (no dataset laundry lists, baseline counts, or decimal overload), 3-beat global closing synthesis (task-method system -> core challenges -> experimental validation and theoretical reference), low-AI-flavor and anti-self-plagiarism auditing, locally scoped \raggedbottom Page-1 vertical-gap fix under twoside \flushbottom, English bold-initial Overfull \hbox elimination, <=8-char zombie-line sweeping, and conflict-guarded Overleaf Git Bridge Pull-Before-Push sync.
---

# 中英文摘要撰写、去 AI 化打磨与排版质检指南 (`thesis-abstract-writing`)

面向计算机硕士/博士学位论文**中文摘要与英文 `Abstract`** 的全链路撰写、全书口径校准、低 AI 味书面润色、整页版面控行以及 Overleaf Git Bridge 安全协同验收指南。

摘要是盲审专家翻开学位论文后最先阅读的“第一门面”，也是决定整篇论文第一印象与学术立意高度的关键窗口。用大模型直接起草或润色中英文摘要时，最容易暴露的八大硬伤包括：

1. **跨章事实口径穿帮**：照搬早期开题大纲或过期草稿，把正文核心章节早已剥离的前置模块、因不可复现删去的私有/辅助实验、已全仓更名的旧方法代号，或已统一调整的分类维度重新带回摘要，造成摘要与正文自相矛盾；
2. **模板化提纲腔与末页溢出空白**：机械使用 `（1）面向……的方法。……` 的分条列举体或 `综上所述` 模板结尾；中文字数失控导致第 3 页掉出 2～5 行，在双面排版（`twoside`）下额外挤出一整页空白偶数页；
3. **研究内容脱离正文 `X.1` 关键问题、主语冗赘或过渡偏口语**：介绍每项工作时只堆砌模块名称而不先点明正文 `X.1` 的核心关键问题；或在具体做法中反复出现“本文设计了……/该方法提出了……”等冗余主语；或混用 `为克服 / 为缓解 / 为突破 / 为应对` 等略显口语的过渡词，削弱博士摘要的凝练书面节奏；
4. **实验验证沦为“数据集报菜名”与“指标流水账”**：在摘要中逐一列出数据集名称、对比基线数量、具体方法名、模型参数量或多位小数指标，既显得琐碎臃肿，又让评审觉得论文被拆散为若干孤立数据集实验，弱化了全篇统一的任务主线；
5. **收束总结逻辑失序或浮夸拔高**：末段未按“任务方法体系 → 应对的核心挑战 → 实验验证与理论参考”的严密语序收尾，或滑向“全面刷新/拿下/有力证实”等宣传体口吻；
6. **AI 味过重与跨章内部查重隐患**：中英文充斥解释性破折号（`——`/`—`/`---`）及典型 LLM 套话（如 `呈……态势`、`delve`、`pivotal`、`unleash`、`landscape`、`principled choice`、`substantial gains`、`synergistic`），或直接粘贴第 1 章 `1.3` 与终章 `X.1` 原句触发内部查重；
7. **摘要首页段落间距异常撕裂与英文右边界超宽**：双面排版模板默认 `\flushbottom` 下，首页大标题压缩版心常差 1～2 pt 排不下末行，触发 `Underfull \vbox (badness 10000)`，迫使 TeX 将十余磅多余垂直空间强行灌入 2～3 个段间距；英文摘要中 `\textbf{X}word` 首字母加粗靠近行末时抑制断词，易产生 `20–30pt Overfull \hbox`；
8. **短尾“僵尸行”与覆盖 Overleaf 手改风险**：中文残留 $\le 8$ 字短尾孤行或英文出现单音节碎片尾行；推送修改至 Overleaf 时若未检测远端新提交，极易覆盖作者在网页端刚手动打磨的精准表述。

本技能针对上述八大硬伤沉淀了**八条实战铁律**与 **6 步闭环工作流**。

---

## 一、八条实战铁律（绝不妥协）

### 铁律 1：以定稿正文第 1～N 章为唯一事实源（零穿帮红线）
- 动笔前必须逐章核实最新定稿的绪论分类维度、各方法章 `X.1` 关键问题、`X.2` 保留模块与唯一方法命名、`X.3`/`X.4` 实际完成的实验范围，以及终章最新口径；
- 严禁从早期大纲、旧摘要或未同步草稿中沿用已删模块、已删私有/辅助实验、旧方法代号或已淘汰黑话；中英文关键词与正文核心术语逐一锁定对齐。

### 铁律 2：自然六段式博士体例与严格整页控字（中文 2 满页 + 英文 3 整页）
- 详见 `references/structure-and-register.md`：
  - 摒弃提纲体编号列表与 `综上所述`，博士 4 项工作采用**六段式自然行文**：**第 1 段**（宏观背景 + 正交任务分类 + 范式适配原则 + 全篇定位，约 400–450 字）+ **第 2～5 段**（`首先 / 其次 / 随后 / 最后` 四项递进研究，每段约 260–305 字）+ **第 6 段**（三拍全局收束，约 125–135 字）；硕士 2～3 项工作按同结构等比缩减段数；
  - 中文全篇严控在 **1,630–1,700 汉字**，严丝合缝占满 **2 整页**（`i–ii`，次页版心饱满度 `85%–95%`），杜绝第 3 页溢出 2～5 行并挤出额外空白偶数页；英文镜像严控在 **850–890 词**，整洁排满 **3 页**（`iii–v`）。

### 铁律 3：工作段采用“核心问题前置 + 方法命名 + 无主语 `具体来说，针对……`”四拍架构
- 详见 `references/structure-and-register.md`：第 2～5 段严格遵循统一的四拍节奏：
  1. **问题前置 + 提出方法**：`首先/其次/随后/最后，针对 [该类任务] 中面临的 [正文 X.1 精确关键问题]，本文提出 \oursX{}（\textbf{...}首字母加粗英文全称）[中文方法名]。`（将方法名紧随首句 `提出` 之后，既一目了然，又能避免英文长全称在句末引发右边界超宽）；
  2. **无主语具体机理一**：`具体来说，针对 [痛点一]，设计/构建/提出 [核心模块一与直白做法]；`
  3. **无主语具体机理二**：`针对 [痛点二]，提出/设计 [核心模块二与直白做法]。`
     - **严禁在 `具体来说，……` 内部重复主语**（禁写 `本文设计了……`、`该方法提出了……`，一律用无主语紧凑动宾句式 `设计……`、`提出……`）；
     - **坚持规范统一的 `针对……` 句式**：避免为了表面变化换用 `为克服 / 为缓解 / 为突破 / 为应对` 等略显口语化的过渡短语，保持博士论文摘要高度一致、严谨庄重的书面节奏。

### 铁律 4：实验验证“克制留白、任务本位”（严禁数据集报菜名）
- 摘要中的实验句仅用 **1 句精炼概括**，必须紧扣**该章所属任务本身**（如 `在 [某类长程任务] 上的大量实验验证了 \oursX{} 在 [核心能力维度] 上的优势/有效性`），而**非**写成 `在 XX 数据集上……`（避免评审产生“若干孤立数据集拼盘、与任务主线脱节”的观感）；
- **严禁在摘要中堆砌具体数据集名、基线个数、对比基线名称、模型参数规格、具体小数指标或细碎消融条目**，把细节留给正文 `X.3` 与终章 `X.1`。

### 铁律 5：收束段严格遵循“任务方法体系 → 核心挑战 → 实验验证与理论参考”三拍语序
- 最后一段（第 6 段）作为全篇总收官，必须按以下三拍依次递进：
  1. **构建任务方法体系**：先总括本文面向核心任务体系构建了机理互补的方法体系；
  2. **系统应对核心挑战**：再凝练点出该体系系统应对的若干项核心瓶颈（与第 1 段及各章 `X.1` 遥相呼应）；
  3. **实验验证与理论参考**：最后以克制客观的语言收束在公开基准与真实场景上的实验验证结论，并点明学术方案与理论参考价值。

### 铁律 6：低 AI 味书面语体、零破折号与跨章防内部查重
- 详见 `references/structure-and-register.md`：
  - 中英文全篇 **0 解释性破折号**（禁用 `——`、`—`、`---`，仅保留标准复合词连字符），**0 公众号/夸大词**，**0 典型英文 LLM 高频词**（`delve / pivotal / unleash / landscape / principled choice / substantial gains / vulnerable to / synergistic`）；
  - 摘要必须独立重述研究逻辑，通过自动化 n-gram 检测确保与第 1 章 `1.3` 及终章 `X.1` 之间 **0 处 $\ge 15$ 字连续汉字机械复制**（专业术语与方法全称除外）。

### 铁律 7：局部 `\raggedbottom` 根治摘要首页段距拉伸与中英零排版瑕疵
- 详见 `references/layout-and-overleaf-git-qa.md`：
  - **首页段间距拉伸根治法**：在双面模板中，若摘要首页因大标题压缩行高出现 `Underfull \vbox (badness 10000)` 并导致段落间距显著大于次页，直接在中文/英文摘要独立 `.tex` 文件首行加入 `\raggedbottom`（仅作用于 `abstract` / `abstract*` 局部环境，100% 不影响正文 `\mainmatter` 的 `\flushbottom`），立刻恢复各页段距均匀一致；
  - **零超宽与零僵尸行**：排查英文 `\textbf{X}word` 引发的右边界 `Overfull \hbox`（通过微调前导短语将其归零），并逐页扫描清零全部中文 $\le 8$ 字短尾孤行与英文孤词尾行。

### 铁律 8：隔离式 Overleaf Git Bridge 冲突保护同步与 `.textLayer` 实测验收
- 详见 `references/layout-and-overleaf-git-qa.md`：
  - 优先采用 `.gitignore` 隔离的独立 `.overleaf-sync/` Git Bridge 镜像仓库（凭证仅存系统钥匙串，不与主 GitHub 仓库混用）完成文本与矢量图的双向同步，避免经浏览器脚本传输大体积二进制载荷；
  - **推送前必须执行远端冲突拦截（Pull-Before-Push Conflict Guard）**：拉取前记录 `before_rev`，若 `before_rev..after_rev` 涉及任何待推送文件，立即中止推送并输出 `diff`，强制先合并作者在 Overleaf 网页端的新手改再提交；
  - 推送重编后，必须在 Overleaf 实测 `.textLayer` 逐页验证页数、段距 `dy` 均匀度及 **0 处 $\le 8$ 字僵尸行**，同时保持本地 `.tex`、独立摘要备份（若有）与 Overleaf 源码 100% 一致。

---

## 二、标准 6 步闭环工作流

### 第 1 步：跨章事实锁定与参考体例对齐
逐一读取定稿的第 1 章（维度定义、任务–方法适配原则）、各核心方法章（`X.1` 关键问题、`X.2` 核心模块与唯一命名、`X.3`/`X.4` 核实实验结论）以及终章最新定稿；明确学位论文模板的摘要页数目标（如博士中文 2 满页 + 英文 3 整页）与关键词规范。

### 第 2 步：Pull-Before-Push 拉取现状并制定 6 段字数预算
先通过 Overleaf Git Bridge 或编辑器同步检查现有中英文摘要底稿（保留作者已有有效手改），逐段分配中文字数预算（P1 约 420 字、P2–P5 各约 280 字、P6 约 130 字）与英文词数预算（总计约 860 词）。

### 第 3 步：撰写中文摘要并执行“问题前置 + 无主语 `针对` + 任务本位实验”精调
按六段式结构完成中文摘要：逐段核查四拍架构（`X.1` 关键问题前置 → 提出方法 → 无主语 `具体来说，针对……，设计……；针对……，提出……` → 一句任务本位实验验证），收束段严格按“任务方法体系 → 核心挑战 → 实验验证与理论参考”排布。

### 第 4 步：撰写地道学术英文 `Abstract` 并执行低 AI 味与防查重审计
在 100% 对齐中文逻辑与术语的前提下，用地道、克制的英文计算机博士书面语重构英文 `Abstract`（绝非逐字中式直译）；同步运行正则与 n-gram 审计，确认中英文 0 破折号、0 禁词/AI 套话、0 内部 `>=15` 字机械重叠、0 数据集报菜名。

### 第 5 步：本地独立目录编译与版面根治体检
在独立临时输出目录运行 `tectonic` / `xelatex` 编译全书，重点检查：
1. `.log` 中 0 Error、0 缺失引用、0 `Overfull \hbox`、0 摘要页 `Underfull \vbox`（必要时在摘要文件首行加局部 `\raggedbottom` 根治首页段距拉伸）；
2. 确认中文摘要严格 2 满页、英文摘要 3 整页，无多出的空白偶数页，且中英文各段末行均无 $\le 8$ 字短尾僵尸行或英文断词孤碎片。

### 第 6 步：冲突保护推送 Overleaf、线上 `.textLayer` 验收与双端收口
经冲突保护脚本安全推送至 Overleaf，触发 `Recompile` 并等待 `output.pdf` 刷新；在浏览器中遍历摘要全部页码的 `.textLayer`，实测验证总页数、首页与次页垂直段距 `dy` 一致性及 0 处僵尸行；同步更新独立摘要 Markdown 备份（若项目维护该文件），保证所有端字节一致。

---

## 三、深度参考文档

- 六段式字数预算、工作段四拍范式（`X.1` 问题前置 / 无主语 `针对` / 任务本位实验 / 三拍收束段）、中英文低 AI 味词典与跨章防查重检测脚本：`references/structure-and-register.md`
- 双面排版 `\flushbottom` 首页段距撕裂根治（局部 `\raggedbottom`）、英文 `\textbf{X}` 超宽修复、隔离式 Overleaf Git Bridge 冲突保护同步脚本及 `.textLayer` `dy` 与僵尸行验收脚本：`references/layout-and-overleaf-git-qa.md`
