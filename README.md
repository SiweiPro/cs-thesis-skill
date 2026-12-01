# 计算机硕博毕业论文写作助手 (`cs-thesis-skill`)

> 📄 English version: [README_EN.md](README_EN.md)

面向**计算机相关专业（计算机科学与技术、软件工程、人工智能、网络空间安全等）硕士/博士学位论文**的模块化 Agent Skill 体系。

把“把几篇零散小论文串成一篇高水平毕业论文”的痛苦过程，沉淀为**可追踪、可防盲审、口径一致、图表原生可编辑**的工程化协作流程。

> 💡 本仓库处于持续迭代阶段（**v0.2.0**）：当前已完整落地计算机毕业论文最核心的**顶层架构与关键配图五件套**（头脑风暴 → 论文标题确定 → 毕业论文框架确定 → 毕业论文总图生成 → 各章“关键问题”配图生成），后续将随实际写作进度持续补充正文撰写、实验分析、去 AI 化润色与答辩模块。

---

## 为什么专门做“计算机硕博毕业论文” Skill？

与普通科研写作或单篇顶会论文不同，中文计算机硕士/博士学位论文有几个非常具体且致命的痛点：

1. **多篇小论文拼盘割裂**：盲审专家最反感“把读研期间发的 2～4 篇论文硬拼成 3～6 章”，缺一条无折返的递进主线。
2. **题目“大而空”或“术语撞车”**：帽子太大（大同行追问未覆盖主流方向）、跨界术语语义劫持（如把“做训练”写成了像“做推理加速”）、“A与B”并列暴露割裂感，或写成低贡献的“XX应用研究”。
3. **目录层级混乱、前后脱节**：绪论 `1.2` / `1.3`、第 2 章相关工作、方法章子节之间对不上号，或者出现臃肿的四级标题。
4. **毕业论文总图千篇一律且不可编辑**：直接拿 AI 画纯图片会文字乱码且无法微调；照搬往届师兄姐模板显得陈旧过时；卡通图标拉低学术质感；改完目录忘了同步总图口径。

本仓库正是针对这四大痛点从实战中提炼出来的结构化技能体系。

---

## 当前核心能力（v0.2.0）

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
[Stage 5] 各章“关键问题”配图生成
 thesis-chapter-problem-figure
 (图+词组 · 原图汉化 · 双轨可编辑 · 哑光深调)
```

| 序号 | 技能名称 | 目录 | 核心解决什么问题 |
|---|---|---|---|
| 0 | **入口路由与门禁** | `skills/using-cs-thesis/` | 自动识别论文所处阶段，防止跳步写作，强制执行五阶段验收门禁 |
| 1 | **头脑风暴** | `skills/thesis-brainstorming/` | 盘点 2～4 项子工作技术内核；构建“理想假设逐章释放”递进阶梯；完成每章方法的“向左/向右”第一性原理必要性论证；凝练关键科学问题 |
| 2 | **论文标题确定** | `skills/thesis-title/` | 控制中文总题在 15～21 字（≤23 字）；单一核心词统摄全篇；大同行/小同行双盲术语排雷；总分平行咬合测试；6 维评分矩阵与地道英文定题 |
| 3 | **毕业论文框架确定** | `skills/thesis-outline/` | 自适应计算机硕士（5–6 章）与博士（6–7 章）纯三级目录体例；强制全篇四重镜像对齐；紧凑对称方法章四节规范；同步产出《框架设计与材料依据.md》与 LaTeX 检查 |
| 4 | **毕业论文总图生成** | `skills/thesis-overview-figure/` | 遵循“自上而下三层纵轴对齐 + 醒目递进红箭头 + 低饱和学术质感 + 去卡通化”规范；内置 Python 脚本一键生成**全原生可编辑 `.pptx` 与 `.drawio`** 源文件 |
| 5 | **各章“关键问题”配图** | `skills/thesis-chapter-problem-figure/` | 面向各章 `X.1 关键问题`：极简“图+词组”、忠实汉化复用原论文图、双轨交付（主图 `.pptx` + 可编辑子图 `mid_results.pptx`）、哑光学术深调方框（`#143270`）与 `--only-slide` 防覆盖机制 |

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

## 推荐对话触发示例

- **头脑风暴**：“我读博/读研期间做了三篇工作（A、B、C），请用 `thesis-brainstorming` 帮我盘点内核、设计递增难度的研究主线，并提炼关键科学问题。”
- **确定标题**：“导师说我现在的题目帽子太大且超过 25 字了，请用 `thesis-title` 帮我做大小同行术语排雷，给出 4 个不超过 21 字的候选题目并做总分咬合测试。”
- **确定框架**：“总标题已锁定，请用 `thesis-outline` 按计算机博士 7 章纯三级目录体例重构大纲，并同步产出《框架设计与材料依据.md》。”
- **生成总图**：“请读取我最新的 `论文标题.md`，用 `thesis-overview-figure` 生成结构化配置并输出原生可编辑的 `.pptx` 和 `.drawio` 研究总图。”
- **各章关键问题配图**：“请用 `thesis-chapter-problem-figure` 对照我第 3～6 章的 `X.1 关键问题` 与原论文图源，先打样第 1 页并同时保存可编辑 `mid_results.pptx`，采用深藏青哑光方框风格。”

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
│   └── thesis-chapter-problem-figure/     # 5. 各章“关键问题”配图（骨架、隐喻库、原图汉化与哑光换肤）
├── plan-template/                         # 论文项目规划模板
├── templates/                             # 博士/硕士总图 & 2×3/三栏关键问题配图 JSON 示例
└── scripts/
    ├── init_thesis_plan.sh                # 初始化论文规划目录
    ├── generate_thesis_overview.py        # 原生可编辑 .pptx + .drawio 总图生成器
    ├── generate_chapter_problem_figure.py # 各章“关键问题”主图 + mid_results 生成与哑光换肤工具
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
- [ ] **v0.3.0** — `thesis-intro-and-related`（绪论与相关工作证据链写作）
- [ ] **v0.4.0** — `thesis-method-and-exp`（核心方法章形式化写作与实验分析模块）
- [ ] **v0.5.0** — `thesis-abstract-and-polish`（中英文摘要凝练与计算机论文去 AI 化润色）
- [ ] **v0.6.0** — `thesis-blind-review-sim`（大同行/小同行模拟盲审与答辩 PPT 生成）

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
