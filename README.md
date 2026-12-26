# 计算机硕博毕业论文写作助手 (`cs-thesis-skill`)

> 📄 English version: [README_EN.md](README_EN.md)

面向**计算机相关专业（计算机科学与技术、软件工程、人工智能、网络空间安全等）硕士/博士学位论文**的模块化 Agent Skill 体系。

### ✍️ 写在前面：为什么要做这个仓库？

最近我自己在写博士毕业论文，手头攒了读博期间的一些小论文。怎么把几篇小论文串成一条经得起盲审推敲的主线、怎么定一个不空泛不撞车的大标题、怎么画出能直接放进 LaTeX 又方便随时改字的原生矢量图、怎么把 AI 生成的“黑话堆砌”改回通顺克制的博士论文语体……每一步都是实打实的坑。

所以我干脆在自己写论文的同时，把**一步步调教 Agent 帮我写毕业论文、画图、核验真实文献、微调排版**的完整过程，按写作进度打包成了这套 Skill：

- **经过真实写作实战检验**：仓库里的每一条规则、每一套工作流和每一个脚本，都是我在自己写毕业论文时一轮轮改稿、编译、修图亲测跑通后才沉淀下来的，不是凭空拍脑袋写的 Prompt 集合。
- **随毕业论文进度持续更新**：我自己写完哪一章、踩完哪些坑、调出什么更顺手的流程，就会第一时间整理同步到这个仓库（目前 **v0.9.0** 已完整跑通顶层架构、全套关键配图、第 1～2 章绪论与相关工作、第 3～6 章核心方法（`X.1` & `X.2`）与全套实验评估及小结（`X.3` & `X.4`）、终章《总结与展望》以及**中英文摘要全链路凝练与排版质检十二件套**，全书从摘要到终章的写作闭环已全部打通；后续将继续打磨盲审模拟与答辩模块）。

如果你也在写计算机硕博毕业论文，或者正头疼怎么把读研期间的小论文串成一篇高水平大论文，希望这套“边写边测”的实战 Skill 能帮你省下不少折腾时间。**觉得有帮助的话，欢迎点个 Star ⭐ 一起蹲后续更新，也欢迎提 Issue 交流写论文和调教 Agent 的踩坑经验！**

> 💡 当前版本 **v0.9.0** 已落地模块：头脑风暴 → 论文标题确定 → 毕业论文框架确定 → 毕业论文总图生成 → 各章“关键问题”配图 → 各章“方法框架”配图 → 第 2 章相关工作与文献核验 → 第 1 章绪论撰写与防查重 → 第 3～6 章核心方法（`X.1` & `X.2`）撰写打磨 → 实验评估与本章小结（`X.3` & `X.4`）全链路撰写与重绘 → 终章《总结与展望》撰写与语体平衡 → 中英文摘要凝练、去 AI 化润色与 Overleaf Git Bridge 协同验收闭环。

---

## 为什么专门做“计算机硕博毕业论文” Skill？

与普通科研写作或单篇顶会论文不同，中文计算机硕士/博士学位论文有几个非常具体且致命的痛点：

1. **多篇小论文拼盘割裂**：盲审专家最反感“把读研期间发的 2～4 篇论文硬拼成 3～6 章”，缺一条无折返的递进主线。
2. **题目“大而空”或“术语撞车”**：帽子太大（大同行追问未覆盖主流方向）、跨界术语语义劫持（如把“做训练”写成了像“做推理加速”）、“A与B”并列暴露割裂感，或写成低贡献的“XX应用研究”。
3. **目录层级混乱、前后脱节**：绪论 `1.2` / `1.3`、第 2 章相关工作、方法章子节之间对不上号，或者出现臃肿的四级标题。
4. **毕业论文总图千篇一律且不可编辑**：直接拿 AI 画纯图片会文字乱码且无法微调；照搬往届师兄姐模板显得陈旧过时；卡通图标拉低学术质感；改完目录忘了同步总图口径。

本仓库正是针对这四大痛点从实战中提炼出来的结构化技能体系。

---

## 当前核心能力（v0.9.0）

```text
[Stage 1] 头脑风暴与主线重构        [Stage 2] 论文标题确定与排雷
   thesis-brainstorming      ──▶          thesis-title
 (递进阶梯 · 双侧论证 · 科学问题)      (≤23字 · 单核统摄 · 大小同行审查)
                                               │
                                               ▼
[Stage 4] 毕业论文总图生成          [Stage 3] 毕业论文框架确定
  thesis-overview-figure     ◀──         thesis-outline
 (原生可编辑 .pptx/.drawio)         (硕博纯三级目录 · 设计依据 · LaTeX同步)
             │
             ▼
[Stage 5] 各章“关键问题”配图        [Stage 6] 各章“方法框架”配图
 thesis-chapter-problem-figure ──▶  thesis-chapter-method-figure
 (图+词组 · 原图汉化 · 哑光深调)     (三轨构建 · 衬线质感 · STIX公式 · 原子防损)
                                               │
                                               ▼
[Stage 8] 第1章《绪论》撰写精调     [Stage 7] 第2章《相关工作》与双表核验
   thesis-intro-writing      ◀──       thesis-related-work
 (着色双表 · 人话改写 · 防查重 · 控行) (同构 ✓/✗ 双表 · 正式语体 · 100% 真实文献)
             │
             ▼
[Stage 9] 核心方法章（X.1 & X.2）   [Stage 10] 实验评估与小结（X.3 & X.4）
    thesis-method-writing    ──▶     thesis-experiment-writing
 (主因聚焦 · 横幅+环绕表 · 数学核查) (脱敏合表 · 矢量重绘 · 拼图填白 · 小结承接)
                                               │
                                               ▼
[Stage 12] 中英文摘要凝练与质检     [Stage 11] 终章《总结与展望》精调
   thesis-abstract-writing   ◀──      thesis-conclusion-writing
 (六段控页 · 无主语针对 · 段距根治) (问题–方法闭环 · 去黑话去口语 · 整页零僵尸行)
```

| 序号 | 技能名称 | 目录 | 核心解决什么问题 |
|---|---|---|---|
| 0 | **入口路由与门禁** | `skills/using-cs-thesis/` | 自动识别论文所处阶段，防止跳步写作，强制执行十二阶段验收门禁 |
| 1 | **头脑风暴** | `skills/thesis-brainstorming/` | 盘点 2～4 项子工作技术内核；构建“理想假设逐章释放”递进阶梯；完成每章方法的“向左/向右”第一性原理必要性论证；凝练关键科学问题 |
| 2 | **论文标题确定** | `skills/thesis-title/` | 控制中文总题在 15～21 字（≤23 字）；单一核心词统摄全篇；大同行/小同行双盲术语排雷；总分平行咬合测试；6 维评分矩阵与地道英文定题 |
| 3 | **毕业论文框架确定** | `skills/thesis-outline/` | 自适应计算机硕士（5–6 章）与博士（6–7 章）纯三级目录体例；强制全篇四重镜像对齐；紧凑对称方法章四节规范；同步产出《框架设计与材料依据.md》与 LaTeX 检查 |
| 4 | **毕业论文总图生成** | `skills/thesis-overview-figure/` | 遵循“自上而下三层纵轴对齐 + 醒目递进红箭头 + 低饱和学术质感 + 去卡通化”规范；内置 Python 脚本一键生成**全原生可编辑 `.pptx` 与 `.drawio`** 源文件 |
| 5 | **各章“关键问题”配图** | `skills/thesis-chapter-problem-figure/` | 面向各章 `X.1 关键问题`：极简“图+词组”、忠实汉化复用原论文图、双轨交付（主图 `.pptx` + 可编辑子图 `mid_results.pptx`）、哑光学术深调方框（`#143270`）与 `--only-slide` 防覆盖机制 |
| 6 | **各章“方法框架”配图** | `skills/thesis-chapter-method-figure/` | 面向各章 `X.2 核心方法总图`：三轨差异化构建（原图精译 / 风格继承 / 跨范式重构）、中英衬线质感统一（`Songti SC` + `Times New Roman`）、图文并茂贡献放大、600 DPI STIX 公式嵌图、ECMA-376 `<a:rPr>` 排序修复、原子保存 CRC 校验与无损合并工具箱 |
| 7 | **第 2 章《相关工作》与文献核验** | `skills/thesis-related-work/` | 解耦“任务演进”与“方法选型”，构建第 1 章纯关键词同构 `✓/✗` 双表；以正式客观博士语体撰写第 2 章（每小节 1～2 句克制局限对应本文）；内置多源 API 脚本 `verify_bib_references.py` 100% 实查文献真实性、正式顶会升级与完整作者，配合每改必编译 PDF 视觉质检 |
| 8 | **第 1 章《绪论》撰写与精调** | `skills/thesis-intro-writing/` | 覆盖 `1.1–1.5` 全节撰写与多轮精调：同页着色同构双表、原生 PPT/Keynote 矢量 PDF 四象限递进图（横置排版）、三段式研究现状与挑战、`1.3` 首次方法名 `\textbf{\underline{...}}` 高亮与“晦涩黑话→通俗人话”机制改写、`1.4` 一章一句防内外查重结构安排、33 字/行 PDF 反短尾行控行及 Overleaf TeX Live 版本对标（内置 `check_intro_quality.py`） |
| 9 | **核心方法章（`X.1` & `X.2`）撰写与打磨** | `skills/thesis-method-writing/` | 经四章博士核心方法全量实战提炼：单一方法命名与聚焦核心主因（含跨章同步第 2 章）、开篇三步因果与概念级精准配引、小论文去冗余与评估探针合理化、全幅水平关键问题图（去括号）+ `wraptable` 环绕任务对照表（无章节号）、大画布原图缩放保真（主题色/隐式线宽/`sm` 箭帽）与多章无损增量 PPTX 合并、并行 `定义 X.3` 与 7 项盲审数学自检（显式损失掩码/词元前缀/可移植宏）、`X.1–X.2.5` 全节“说人话”去黑话、单行表格与长公式防掉行、PDF `<4 字` 短尾/页首冒号寡行清零及 Overleaf 全程 Pull-Before-Push 闭环 |
| 10 | **实验评估与小结（`X.3` & `X.4`）撰写与精调** | `skills/thesis-experiment-writing/` | 面向各章 `X.3 性能验证` 与 `X.4 本章小结`：与 `X.2` 双向口径锁死（含不可复现子任务删节与反向清理）、企业脱敏与公开数据集规范、两类出版级主实验表（横置 `sidewaystable` 合表 + 精致淡灰细线 `\midrule[0.35pt]` 分组递进表，彻底免疫 `colortbl+multirow`/`ulem` 暗坑）、原论文风格复刻重绘（`matplotlib 3.7` 零缺字衬线配方、鲁棒性“同骨架同色配对 + 去点虚线”、独立可修改 Python 源码归档）、双视角案例分析（`2×2` 漂移诊断 + 局域汉化 `.pptx` 保英文语境与 Keynote 导出）、四维文字去 AI 味/去公众号/去黑话/讲人话精修、图注零增行一句话结论、拼图精准填白与 Overleaf `waitForFunction` 全量 `≤7 字` 僵尸行清零 |
| 11 | **终章《总结与展望》撰写与语体平衡** | `skills/thesis-conclusion-writing/` | 面向学位论文最后一章《总结与展望》：以核心方法章正文为唯一事实源杜绝已删旧模块/旧实验穿帮、`7.1` 统一“本文研究…”主语并按 `X.1` 关键问题 → 对应方法（大白话做法）→ 解决该问题 → 实证闭环四拍写作、`7.2` 客观建设性边界（杜绝过度自我拆台）与 `7.3` 跨章前沿升维展望、段首主旨句“3 秒看懂”改写、“先去黑话 → 再去口语”两阶段博士书面语体平衡、整页控版消除末页稀疏溢出，以及 Overleaf Pull-Before-Push 局部增量同步与全页 `≤8 字` 僵尸行清零 |
| 12 | **中英文摘要撰写与去 AI 化质检** | `skills/thesis-abstract-writing/` | 面向学位论文中文摘要与英文 `Abstract`：以定稿全书正文为唯一事实源零穿帮、自然六段式严控中文 2 满页与英文 3 整页、工作段“正文 `X.1` 关键问题前置 + 方法命名 + 无主语 `具体来说，针对……` + 任务本位克制实验（拒绝数据集报菜名与基线流水账）”四拍架构、收束段“任务方法体系 → 核心挑战 → 实验验证与理论参考”三拍语序、中英文低 AI 味词典与跨章 `≥15` 字防内部查重审计、局部 `\raggedbottom` 根治双面模板首页段距拉伸与英文 `\textbf{X}` 超宽修复，以及隔离式 Overleaf Git Bridge 冲突保护同步与 `.textLayer` 实测零僵尸行 |

---

## 适用平台与安装

本仓库遵循开放 Agent Skills 规范，支持主流 AI 编程与写作助手：

| 平台 | 配置 / 发现方式 |
|---|---|
| **VS Code / GitHub Copilot** | 链接至 `~/.copilot/skills/` 或放入项目根目录 |
| **Claude Code** | `.claude-plugin/plugin.json` 或链接至 `~/.claude/skills/` |
| **Cursor** | `.cursor-plugin/plugin.json` |
| **Codex** | `.codex/INSTALL.md`（链接至 `~/.agents/skills/`） |
| **OpenCode** | `.opencode/INSTALL.md` |
| **Gemini CLI / 其他** | `GEMINI.md` / `AGENTS.md` |

### 快速安装（macOS / Linux 一键接入）

```bash
# 1. 克隆仓库到本地技能仓库目录
git clone https://github.com/SiweiPro/cs-thesis-skill.git ~/.agents/repos/cs-thesis-skill

# 2. 符号链接到你使用的平台技能目录（按需执行）
for target in ~/.copilot/skills ~/.claude/skills ~/.agents/skills; do
  mkdir -p "$target"
  for d in ~/.agents/repos/cs-thesis-skill/skills/*/; do
    ln -sfn "$d" "$target/$(basename "$d")"
  done
done
```

### 在具体论文项目中初始化规划目录

```bash
bash ~/.agents/repos/cs-thesis-skill/scripts/init_thesis_plan.sh /path/to/your-thesis
```

会在你的论文目录下生成 `plan/thesis-overview.md`、`plan/progress.md` 与 `plan/stage-gates.md`，用于跨会话保留主线决策、导师意见与阶段验收记录。

---

## 一键生成原生可编辑论文总图示例

`scripts/generate_thesis_overview.py` 支持从一份简洁的 JSON 配置同时生成 **PowerPoint / Keynote / WPS 原生可编辑的 `.pptx`** 以及 **Draw.io 原生矢量 `.drawio`**（可直接导出矢量 PDF/SVG 插入 LaTeX）：

```bash
# 安装 python-pptx（若仅生成 .drawio 则零第三方依赖）
pip install python-pptx

# 生成 4 项工作博士论文总图示例
python3 scripts/generate_thesis_overview.py \
  --config templates/example-phd-4works.json \
  --pptx out/phd-overview.pptx \
  --drawio out/phd-overview.drawio

# 生成 3 项工作硕士论文总图示例
python3 scripts/generate_thesis_overview.py \
  --config templates/example-master-3works.json \
  --pptx out/master-overview.pptx \
  --drawio out/master-overview.drawio
```

内置特性：
- 自适应 **2 / 3 / 4 项核心工作**网格排布，同行模块卡片严格齐平；
- 全原生形状与文本，**关闭廉价阴影**，低饱和轻盈学术配色 + 三阶渐深砖红递进箭头；
- 支持行内数学下标语法（如 `π_{θ}` 自动转为标准下标）；
- 零卡通贴纸，保证缩印至 A4 纸正文宽度时字号依然清晰。

### 真实脚本生成效果预览（100% 原生可编辑 `.pptx` / `.drawio`）

**博士论文 4 项递进工作总图示例**（`templates/example-phd-4works.json`）：

![博士论文 4 项递进工作研究总图示例](img/example-phd-overview.png)

**硕士论文 3 项递进工作总图示例**（`templates/example-master-3works.json`）：

![硕士论文 3 项递进工作研究总图示例](img/example-master-overview.png)

---

## 一键生成各章“关键问题”可编辑配图示例（v0.2.0 新增）

`scripts/generate_chapter_problem_figure.py` 支持 **`2×3` 矛盾–解法矩阵** 与 **三栏对称演化流** 两种骨架，一键同时生成**主图 `.pptx` + 全可编辑子图 `mid_results.pptx`**，并支持 `--only-slide N` 单页增量更新与 `--restyle-boxes-only` 哑光深调局部换肤：

```bash
# 生成 2×3 矛盾-解法对称骨架 + 可编辑中间子图（深藏青 #143270 哑光方框）
python3 scripts/generate_chapter_problem_figure.py \
  --config templates/example-chapter-problem-2x3.json \
  --pptx out/chapter_problem_2x3.pptx \
  --mid-pptx out/mid_results_2x3.pptx \
  --palette deep_navy

# 生成三栏对称演化流骨架
python3 scripts/generate_chapter_problem_figure.py \
  --config templates/example-chapter-problem-3col.json \
  --pptx out/chapter_problem_3col.pptx \
  --mid-pptx out/mid_results_3col.pptx \
  --palette deep_navy

# 已有 PPT 仅将结构性白字方框精准换肤为哑光深藏青（不动虚线框与内嵌配图，自动备份）
python3 scripts/generate_chapter_problem_figure.py \
  --restyle-boxes-only figures/existing_intro.pptx \
  --palette deep_navy
```

**`2×3` 矛盾–解法对称骨架示例**（`templates/example-chapter-problem-2x3.json`）：

![研究内容关键问题 2x3 骨架示例](img/example-chapter-problem-2x3.png)

**三栏对称演化流骨架示例**（`templates/example-chapter-problem-3col.json`）：

![研究内容关键问题三栏骨架示例](img/example-chapter-problem-3col.png)

---

## 各章“方法框架”配图工具箱与示例（v0.3.0 新增）

`scripts/method_pptx_toolkit.py` 针对计算机学位论文多页 `X.2` 方法架构 `.pptx` 提供全链路工程护航——覆盖 **ZIP CRC-32 与图片完整性审计**、**ECMA-376 `<a:rPr>` 严格排序宋体修复（防 PowerPoint 吞字）**、**600 DPI 透明底 STIX 公式渲染**、**单页提取与无损原子合并修复** 以及 **可编辑宽屏方法架构图示例生成**：

```bash
# 1. 对多页方法图 PPTX 执行深度体检（CRC-32 / 全图片 PIL 解码 / rId / rPr 排序 / 字体 / 锁文件）
python3 scripts/method_pptx_toolkit.py audit --pptx figures/method_figures.pptx

# 2. 一键原子修复指定页面的中英衬线字体（Songti SC + Times New Roman）与 <a:rPr> 顺序
python3 scripts/method_pptx_toolkit.py fix-fonts \
  --pptx figures/method_figures.pptx --slides 1,3 \
  --cn-font "Songti SC" --latin-font "Times New Roman"

# 3. 渲染 600 DPI 透明底紧裁 STIX 公式 PNG（与 Times New Roman 完美契合）
python3 scripts/method_pptx_toolkit.py render-latex \
  --expr '\mathcal{L}(\theta)=\frac{1}{L}\sum_{r,k}\tilde{w}_{r,k}\,D_{\mathrm{KL}}(\pi_\theta\|\pi_T)' \
  --out assets/eq_loss.png --dpi 600 --fontset stix

# 4. 生成 20×8 in 原生可编辑多模块方法架构图示例
python3 scripts/method_pptx_toolkit.py demo \
  --config templates/example-chapter-method.json \
  --out out/example-chapter-method.pptx
```

**多模块图文并茂方法框架图示例**（`templates/example-chapter-method.json`，100% 原生可编辑 `.pptx`）：

![研究内容方法框架图示例](img/example-chapter-method.png)

---

## 推荐对话触发示例

- **头脑风暴**：“我读博/读研期间做了三篇工作（A、B、C），请用 `thesis-brainstorming` 帮我盘点内核、设计递增难度的研究主线，并提炼关键科学问题。”
- **确定标题**：“导师说我现在的题目帽子太大且超过 25 字了，请用 `thesis-title` 帮我做大小同行术语排雷，给出 4 个不超过 21 字的候选题目并做总分咬合测试。”
- **确定框架**：“总标题已锁定，请用 `thesis-outline` 按计算机博士 7 章纯三级目录体例重构大纲，并同步产出《框架设计与材料依据.md》。”
- **生成总图**：“请读取我最新的 `论文标题.md`，用 `thesis-overview-figure` 生成结构化配置并输出原生可编辑的 `.pptx` 和 `.drawio` 研究总图。”
- **各章关键问题配图**：“请用 `thesis-chapter-problem-figure` 对照我第 3～6 章的 `X.1 关键问题` 与原论文图源，先打样第 1 页并同时保存可编辑 `mid_results.pptx`，采用深藏青哑光方框风格。”
- **各章方法框架配图**：“请用 `thesis-chapter-method-figure` 按三轨策略帮我构建第 3～6 章中文 `method` 框架图（统一 `Songti SC + Times New Roman` 衬线质感、图文并茂放大核心贡献、600 DPI STIX 公式嵌图，并跑完 CRC 与 `rPr` 全量审计）。”
- **第 2 章《相关工作》与文献核验**：“请用 `thesis-related-work` 帮我在第 1 章构建纯关键词同构 `✓/✗` 任务—方法双表，以正式博士论文语体撰写第 2 章《相关工作》（每小节 1～2 句客观指出局限并衔接本文），用 `verify_bib_references.py` 实查全部文献的真实性、完整作者与正式发表会议，编译最新 PDF 并同步至 Overleaf。”
- **第 1 章《绪论》撰写、通俗精调与防查重**：“请用 `thesis-intro-writing` 帮我撰写/精调第 1 章《绪论》：在 1.1 中同页并置带底纹映射的任务—方法双表，1.2 按精炼三段式配合矢量 PDF 图，把 1.3 里晦涩堆砌的机制说明改写成人能一眼看懂的学术表达并统一加粗下划线首字母，精简 1.4《结构安排》避免内外查重，用 `check_intro_quality.py` 体检并同步到 Overleaf 编译消除短尾孤行。”
- **核心方法章（第 3～6 章 `X.1` & `X.2`）撰写与出版级打磨**：“请用 `thesis-method-writing` 帮我把这篇顶会小论文改写成第 X 章的 `X.1 关键问题` 与 `X.2 核心方法阐述`：删去次要工程枝节聚焦核心主因并同步第 2 章口径，采用全幅水平关键问题图（无损合入 `关键问题.pptx` 并导矢量 PDF）+ 右侧 `wraptable` 环绕任务对照表，按并行定义与 `\subsubsection` 体例逐式自检维度/掩码/前缀与可移植数学宏，将 `X.1–X.2.5` 中的黑话全部改成人话，在 Overleaf 编译后清零所有 `<4 字` 短尾行与页首冒号寡行。”
- **实验评估与本章小结（`X.3` & `X.4`）撰写、矢量重绘与版面质检**：“请用 `thesis-experiment-writing` 帮我撰写第 X 章的 `X.3 性能验证` 与 `X.4 本章小结`：严格对齐 `X.2` 去冗余口径，把企业平台名全篇脱敏并中性表述公开数据集，将 4 个数据集的主实验合进一张横置 `sidewaystable`（避免 `colortbl+multirow` 遮字和 `ulem` 报错），把原绘图脚本数据重绘成 `Songti SC + Times New Roman` 中文矢量 PDF、高精汉化 Case Study PPTX，在线核验并升级新增基线文献，编译后出整页拼图填平 `\flushbottom` 留白并清零 `<4 字` 短尾行。”
- **终章《总结与展望》重写、语体平衡与 Overleaf 验收**：“请用 `thesis-conclusion-writing` 帮我重写第 7 章《总结与展望》：严格对齐第 3～6 章正文已核实实验口径（不带入已删实验），7.1 统一用‘本文研究……’并紧扣每章 `X.1` 关键问题讲清对应方法和解决效果，7.2 建设性界定适用边界不自我拆台，7.3 凝练跨章节前沿展望；把 7.2/7.3 开头黑话和正文都改得通俗清晰又不口语化，控版收束在整页并同步 Overleaf 清零所有 `≤8 字` 短尾僵尸行。”
- **中英文摘要凝练、去 AI 化打磨与 Overleaf Git 验收**：“请用 `thesis-abstract-writing` 对齐定稿全书重写中文摘要与英文 `Abstract`：采用自然六段式严控中文 2 满页、英文 3 整页；工作段先点明正文 `X.1` 关键问题再提出方法，用无主语的 `具体来说，针对……` 讲清机理，实验句按任务本位克制收束（不列数据集名和基线个数），末段按‘任务方法体系 → 核心挑战 → 实验验证与理论参考’收官；去 AI 味、零破折号、用局部 `\raggedbottom` 解决首页段距拉大，并通过冲突保护的 Overleaf Git Bridge 同步验证零僵尸行。”

---

## 仓库目录结构

```text
cs-thesis-skill/
├── README.md                              # 中文文档
├── README_EN.md                           # 英文文档
├── SKILL.md / AGENTS.md / CLAUDE.md / GEMINI.md
├── .claude-plugin/ & .cursor-plugin/      # 插件元数据
├── .codex/ & .opencode/                   # 平台安装指引
├── skills/
│   ├── using-cs-thesis/                   # 入口路由与门禁
│   ├── thesis-brainstorming/              # 1. 头脑风暴（含主线范式与盲审防御参考）
│   ├── thesis-title/                      # 2. 论文标题确定（含排雷库与6维评分表）
│   ├── thesis-outline/                    # 3. 毕业论文框架确定（含硕博模板与依据模板）
│   ├── thesis-overview-figure/            # 4. 毕业论文总图生成（含视觉规范与Schema）
│   ├── thesis-chapter-problem-figure/     # 5. 各章“关键问题”配图（骨架、隐喻库、原图汉化与哑光换肤）
│   ├── thesis-chapter-method-figure/      # 6. 各章“方法框架”配图（三轨构建、衬线质感、OOXML排雷与原子质检）
│   ├── thesis-related-work/               # 7. 第2章《相关工作》撰写、同构双表设计与真实文献全量核验
│   ├── thesis-intro-writing/              # 8. 第1章《绪论》撰写、着色双表、通俗机制改写、防查重结构与排版精调
│   ├── thesis-method-writing/             # 9. 第3～6章核心方法（X.1 & X.2）撰写、盲审数学自检、说人话打磨与版面清零
│   ├── thesis-experiment-writing/         # 10. 各章实验评估与小结（X.3 & X.4）撰写、合表排雷、中文矢量重绘与拼图质检
│   ├── thesis-conclusion-writing/         # 11. 终章《总结与展望》撰写、问题–方法闭环、去黑话去口语精调与 Overleaf 控版质检
│   └── thesis-abstract-writing/           # 12. 中英文摘要凝练、六段控页、无主语针对范式、低 AI 味防查重与 Overleaf Git Bridge 质检
├── plan-template/                         # 论文项目规划模板
├── templates/                             # 硕博总图、关键问题配图与方法框架配图 JSON 示例
└── scripts/
    ├── init_thesis_plan.sh                # 初始化论文规划目录
    ├── generate_thesis_overview.py        # 原生可编辑 .pptx + .drawio 总图生成器
    ├── generate_chapter_problem_figure.py # 各章“关键问题”主图 + mid_results 生成与哑光换肤工具
    ├── method_pptx_toolkit.py             # 各章“方法框架”PPTX 审计、字体修复、STIX公式渲染与无损合并工具箱
    ├── verify_bib_references.py           # 多源 API（DBLP/arXiv/OpenAlex）全量真实参考文献核验脚本
    ├── check_intro_quality.py             # 第1章《绪论》可读性、首现高亮、矢量图与内外防查重自动体检脚本
    └── check_skill_integrity.py           # 仓库完整性与隐私卫生自动检查
```

---

## 持续维护路线图（Roadmap）

本仓库会随真实学位论文撰写进度持续打磨与扩充：

- [x] **v0.1.0** — `using-cs-thesis`（路由门禁）
- [x] **v0.1.0** — `thesis-brainstorming`（头脑风暴、递进主线与盲审防御）
- [x] **v0.1.0** — `thesis-title`（论文标题确定与术语排雷）
- [x] **v0.1.0** — `thesis-outline`（硕博纯三级框架与设计依据）
- [x] **v0.1.0** — `thesis-overview-figure`（原生可编辑研究总图 `.pptx`/`.drawio`）
- [x] **v0.2.0** — `thesis-chapter-problem-figure`（各章“关键问题”配图、原论文图汉化复用与双轨可编辑生成）
- [x] **v0.3.0** — `thesis-chapter-method-figure`（各章“方法框架”配图：三轨构建法、衬线排版质感、图文并茂贡献放大、STIX 公式嵌图与 OOXML 原子防损坏工具箱）
- [x] **v0.4.0** — `thesis-related-work`（第 2 章《相关工作》、第 1 章同构 `✓/✗` 任务—方法双表设计、正式博士语体与多 API 真实文献全量核验工具）
- [x] **v0.4.1** — `thesis-related-work` 精修（规范作者/方法作主语、小节末克制留白、节首三句范式、反短尾行与 Overleaf 协同及 `--check-prose` 审计）
- [x] **v0.5.0** — `thesis-intro-writing`（第 1 章《绪论》全链路撰写、同页着色双表、矢量四象限图、三段式挑战、通俗机制改写、防查重结构安排、PDF 控行质检与 `check_intro_quality.py`）
- [x] **v0.6.0** — `thesis-method-writing`（核心方法章 `X.1` & `X.2` 全链路撰写与四章实战沉淀：单一命名与核心主因聚焦、跨章口径同步、水平通栏图 + `wraptable` 环绕表、原图缩放保真与多章无损合并、7 项盲审数学自检、全节“说人话”去黑话、PDF 寡尾行清零与 Overleaf 协同闭环）
- [x] **v0.7.0** — `thesis-experiment-writing`（各章实验评估 `X.3` 与本章小结 `X.4` 全链路撰稿与重绘：与 `X.2` 零穿帮、企业脱敏与公开基准规范、四数据集统一横置 `sidewaystable` 与 `colortbl+multirow`/`ulem` 排雷、`Songti SC + Times New Roman` 中文矢量数据图重绘与案例 PPTX 汉化、多源基线文献升级、`\FloatBarrier` 锁图与拼图填平 `\flushbottom` 留白）
- [x] **v0.7.1** — `thesis-experiment-writing` 深度精修（不可复现任务删节与 `X.2` 清理、精致淡灰细线分组递进主表与自适应 `cc|cc` 超参表、原图风格复刻与独立 Python 代码归档、鲁棒性同骨架同色配对 + 去点虚线、双视角案例图与 Keynote 导出兜底、四维去黑话/去公众号/去 AI 机械报数/反过度压缩讲人话诊所、图注零增行结论句、分页底部精准填白与 Overleaf `waitForFunction` 全量 `≤7 字` 僵尸行清零）
- [x] **v0.7.2** — `thesis-experiment-writing` 二轮实战升级（`sidewaystable` 超 20 行纵高截断排雷与竖版横跨分组横幅主表模板 C、双案例轨迹表同浮动页合排防留白模板 D、消融柱状图严格对称居中加宽 + 参考线外置白底框、全区间主结论防窄化与离线数据质量门槛对比、案例分析及 `X.4 本章小结` 大白话短句诊所、`≤8 字` 僵尸行清零与 Overleaf 实图验收/根 `main.bib` 缓存刷新/非目录上传安全守则）
- [x] **v0.7.3** — `thesis-experiment-writing` 三轮实战精修（“子训练任务”与“评测数据集 vs 评估指标”术语边界锁死、纯净中文主表头/简洁骨架横幅/表题补全列头缩写、`[t!]` 图表正文同页混排告别孤立独占页、两单项消融升级无虚线 4 满柱图与草稿水印清零、单案例超长程全页轨迹表模板 E（`0.16` 窄评述 / `0.68` 宽思考 + 基线失败对比选例 + 缺字清洗）、全文解释性破折号清零及消融分析通俗人话诊所）
- [x] **v0.8.0** — `thesis-conclusion-writing`（终章《总结与展望》全链路重写与多轮打磨：以核心方法章正文为唯一事实源杜绝已删旧模块/旧实验穿帮、统一“本文研究…”主语并按 `X.1` 关键问题 → 对应方法 → 解决效果 → 实证闭环组织 `7.1`、建设性不拆台 `7.2` 边界与跨章前沿升维 `7.3` 展望、段首主旨句“3 秒看懂”改写、“先去黑话 → 再去口语”两阶段博士书面语体平衡、整页控版消末页溢出及 Overleaf Pull-Before-Push 局部增量同步与全页 `≤8 字` 僵尸行清零）
- [x] **v0.9.0** — `thesis-abstract-writing`（中英文摘要全链路凝练与去 AI 化质检：全书正文事实锁死、六段式严控中文 2 满页与英文 3 整页、`X.1` 关键问题前置 + 无主语统一 `针对……` 范式、任务本位克制实验验证与三拍收束段、中英文低 AI 味词典与跨章防内部查重审计、局部 `\raggedbottom` 根治双面模板首页段距拉伸、英文 `\textbf{X}` 超宽修复及隔离式 Overleaf Git Bridge 冲突保护同步与 `.textLayer` 实测零僵尸行）
- [ ] **v1.0.0** — `thesis-blind-review-sim`（大同行/小同行模拟盲审与答辩 PPT 生成）

## 维护与校验

新增或修改技能后，运行跨平台完整性检查脚本：

```bash
python3 scripts/check_skill_integrity.py
```

## 致谢与参考

- 项目架构与多平台技能组织方式参考了 [Norman-bury/research-writing-skill](https://github.com/Norman-bury/research-writing-skill)。
- 关键科学问题凝练方法吸收了优秀中文科研/基金写作规范与计算机学位论文盲审实战经验。

## License

[MIT](LICENSE)
