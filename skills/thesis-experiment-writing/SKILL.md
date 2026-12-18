---
name: thesis-experiment-writing
description: Use when drafting, adapting from published papers, or polishing the performance evaluation and chapter summary sections (X.3 性能验证 and X.4 本章小结) of a Computer Science Master's or PhD thesis — covers cross-section terminology lock & unreproducible-task pruning with X.2, corporate/platform anonymization & neutral public-dataset framing, three publication-grade main-table templates (landscape sidewaystable, grouped-backbone thin-gray-rule table, and upright portrait full-width-banner table avoiding >20-row sidewaystable height clipping, fixing colortbl+multirow header masking and ulem crashes), single-float twin case-study packing without half-page blanks, faithful source-style Songti+Times New Roman vector chart re-plotting (probe-paired colors with markerless dashed baselines, strictly symmetric centered chunky ablation bars with external reference badges, matplotlib 3.7 CJK fallback, standalone modifiable Python archive), dual-view Case Study (2x2 drift diagnostics + selective-header PPTX localization with Keynote PDF export), full-range conclusion-first captions, 4-dimension prose refinement (eliminating jargon like '探针', blogisms like '呈……态势', AI combinatoric counts, over-compressed mechanism prose, and run-on case-study/X.4 jargon walls), live multi-API citation upgrades, contact-sheet whitespace filling, full-page waitForFunction zombie-line (<=8-char) sweeping, and safe Overleaf Pull-Before-Push sync (root-only main.bib & cache-clear recovery, non-directory upload selector, mandatory live screenshot check on complex tables).
---

# 核心方法章实验评估与小结（`X.3 性能验证` 与 `X.4 本章小结`）全链路撰写、重绘与精调指南 (`thesis-experiment-writing`)

面向计算机硕士/博士学位论文**各核心方法章的 `X.3 性能验证` 与 `X.4 本章小结`**全流程撰写、原论文图表风格复刻重绘、独立可修改绘图代码归档、多轮文字去 AI 味精调以及出版级 LaTeX/Overleaf 版面调优指南。

把已发表顶会论文的 Experiments 与 Conclusion 改写为中文计算机硕博学位论文的 `X.3` 与 `X.4`，最容易在盲审与排版环节翻车的十二大硬伤包括：
1. **与 `X.2` 去冗余/删任务口径穿帮、脚本笔误照搬**：`X.2` 已剥离旧前置模块，或因私有数据不可复现已删去某子任务，结果 `X.2.1`/`X.2.5`/`X.3.2` 中仍残留旧任务或旧辅助模型，或照搬绘图脚本里的旧缩写笔误；
2. **敏感实名未脱敏、公开数据集措辞自降可信度**：保留真实企业或商业平台实名且缺隐私合规脚注；引入开源公开数据集验证可复现性时反复强调“合成数据集”，无端招致盲审质疑；
3. **主实验表黑线泛滥、对齐失衡与三大 LaTeX 暗坑**：分组主实验表堆砌过多粗黑 `\midrule` 与竖线、全表乱加下划线与底纹；或踩中 `ulem` `\ul{...}` 包裹数学值报错、`colortbl` 着色表头 `\multirow{2}` 吞字、固定列宽导致单字折行；
4. **擅改原论文图风格、图色混杂且不归档可改代码**：不按原图风格复刻或偷懒只画一半数据集；鲁棒性对比图把同一骨架的本文曲线与均匀基线拆成不同颜色并在基线上画满点，既看不清趋势又难逐骨架对比；绘图脚本随手丢在临时目录让作者日后无法修改；
5. **案例分析单薄或把英文节点文本硬机翻**：只有单一案例视角缺少量化漂移证据；或将原论文 `.pptx` 案例图中的英文实体名与真实评论全部生硬机翻破坏原语境；PowerPoint AppleScript 沙箱报错导致导出卡死；
6. **文字充斥生造黑话、公众号口语与 AI 机械报数腔**：把通用动态图骨干生硬称作“探针 / `Probe`”（连坐标轴都没放过）；写出“拿下 X 项最优 / 双双登顶 / 全面刷新”等公众号浮夸词；每节反复报“共计 24 组配置 / 跨全部 24 组 / 单调上升阶梯”等典型 AI 套话；
7. **反过度压缩：为省字数把公式抗噪机理解释压成电报黑话**：写出“单位权重 1 保底避免梯度归零”这类晦涩短语，审稿人一眼看不懂因果；
8. **图注缺少结论概括、或补写后把整页正文顶乱**：案例图注只罗列画了什么却不点明核心结论；或补写后撑出新行把已排齐的页面顶散；
9. **实验子节顺序割裂、改题忘同步目录**：未将同组模型实验相邻归组，或收紧小节标题后忘同步节首导语与总大纲文档；
10. **盲抄旧小论文 `.bib` 带入过期预印本**：把早已录用顶会/顶刊的基线仍写成旧 arXiv 预印本或缺失页码；
11. **`\FloatBarrier` 底部留白与 `\flushbottom` 弹性白带未填平**：页底因大图被推至下一页空出 10%～15% 白带，或被 `\flushbottom` 拉散在页中小标题上下；
12. **虚拟滚动漏扫“僵尸行”与 Overleaf 覆盖作者线上微调**：未等待 PDF.js 每页文本层加载完导致大量 1～7 字“僵尸行”漏网，或整文件上传覆盖冲掉作者在 Overleaf 上刚手动精修的表题与句式。

本技能针对上述十二大硬伤沉淀了**十条实战铁律**与 **7 步闭环工作流**。

---

## 一、十条实战铁律（绝不妥协）

### 铁律 1：全章口径零穿帮、不可复现任务果断删节与全面脱敏
- **与 `X.2` 双向口径锁死**：通篇统一学位论文定稿单一方法名（`\oursX{}`），彻底清除 `X.2` 已剥离旧模块及脚本笔误；若因私有数据不可复现删去某子任务并将 `X.3.3` 收紧为简洁的 **`效果评估`**，必须同步反向清理 `X.2.1` 任务定义与 `X.2.5` 损失函数中的残留句，并联动更新 `X.3` 节首导语与 `毕业论文框架.md`；
- **企业脱敏 + 公开基准中性化**：涉及真实工业数据时首次配隐私合规脚注并全篇脱敏为“某/该业务平台”（全局 `grep` 品牌名 0 命中）；开源公开基准全章统一称作**公开数据集**，绝不反复贴“合成”标签。

### 铁律 2：对标优秀博士论文的 `X.3.1` / `X.3.2` 骨架与两段式 `X.4 本章小结`
- **`X.3.1 数据集和对比算法`**（详见 `references/exp-structure-and-tables.md`）：合规脚注（如适用）+ 单行紧凑统计表（`表 X-2`）+ 强调按时间顺序严格切分防泄漏；对比基线先用 1 句概括大类与数量（防 `Overfull \hbox`），再用 `itemize` 逐条简述并配实查文献；
- **`X.3.2 实验设置`**：显式给出关键指标公式（如 `Recall@K`、`KS`、`MRR`）与意义；4 列成对默认超参数表（`表 X-3`）优先采用 `@{ }cc|cc@{ }` 自适应列宽配合 `\resizebox{\textwidth}{!}`，彻底消除窄列单字折行；
- **克制在线评估与两段式 `X.4`**：工业在线评估如受合规限制以客观文字汇报相对提升百分比即可；`X.4 本章小结` 固定两段式（第 1 段闭环凝练难点、机制与综合验证；第 2 段以 1 句自然过渡引出下一章在递进阶梯上的新挑战）。

### 铁律 3：三类出版级主实验表（含 `sidewaystable` 纵高截断排雷）与三大表格暗坑免疫
- **场景 A（主集 + 公开集 12～15 列且行数 $\le 20$ 行）**：采用横置整页 `\begin{sidewaystable}` 合为一张统一主表；**⚠️ 硬预警**：超过 ~20 行的长表严禁硬塞进 `sidewaystable`（`\resizebox{\textwidth}{!}` 只缩横宽 $\approx 22\text{ cm}$ 而不限横高 $\approx 15\text{ cm}$，极易把表题与末行 `本文方法` 直接切出页边！）；
- **场景 B（上方独立基线 + 下方多骨架分组递进表）**：去掉首列黑竖线，改用极细淡灰列隔线（`!{\color{black!22}\vrule width 0.4pt}`）与柔灰分组横线（`\midrule[0.35pt]`）；上方独立基线名用 `\multicolumn{1}{c}` 居中，下方骨架与 `\quad` 变体左对齐，两阶柔蓝底纹（`tblBlue!25/55`）下本文完整方法全行标粗；
- **场景 C（多基座短数值 25～35 行主表 → 竖版横跨分组横幅单页表）**（完整代码见 `references/exp-structure-and-tables.md`）：当各列为 4 字符短数值（如无 `±` 的 `Pass@1/F1`）且超过 20 行时，直接用**正常竖版 `\begin{table}[p]`**，将最左侧“类别/基座”列改为 4～5 条**横跨整表的浅灰分组小标题行**（`\rowcolor{black!6}\multicolumn{12}{c}`），配 `\arraystretch{1.24}` 与柔蓝高亮本文行，告别歪头看表与截断风险；
- **三大 LaTeX 暗坑免疫**：带 `$\pm$` 数值次优一律用 `\underline{...}`（禁用 `ulem` 的 `\ul{...}`）；两行着色表头必用 `\multirow{-2}` 放第二行防吞字；等宽下标写作 `\texttt{w/ MTA}${}_{\mathrm{MLP}}$`。

### 铁律 4：原论文风格忠实复刻、全量数据集呈现与可修改 Python 代码归档
- **忠实原图风格 + 全量数据展示**：参考原论文 Figure 绘图时严格保持原始视觉骨架（开放坐标轴、黑边分组柱、纹理消融柱 + 下方基线阴影、空心三角参数曲线），替换为最新实验结果并完整展示全部数据集（如 `2×4` 全矩阵），同步修复原脚本中的柱组偏移或顺序错位 Bug；
- **`matplotlib 3.7` 零缺字衬线配方**：`pdf.fonttype = 42`、`mathtext.fontset = "stix"`、`font.family = ["Times New Roman", "Songti SC"]`，且**严禁在同一标签字符串中混排 `$...$` 数学模式与中文**（防 STIX 引擎接管汉字报缺字）；
- **独立可修改脚本归档**：按原论文子目录结构（`noise/`、`different_llms/`、`ablation/`、`parameter/`、`case_study/`）归档全部 Python 脚本至独立工程目录，双输出 PDF 至本目录与论文 `figs/`，便于作者后续随时微调。

### 铁律 5：鲁棒性同色配对、消融柱状图严格对称居中与多子图零碰撞验收
- **鲁棒性多骨架对比黄金配色**（详见 `references/vector-charts-and-page-qa.md`）：同一骨架模型的“本文抗噪曲线”与“均匀基线”**必须共享同一色系**——本文曲线用不透明实线 + 星标（`alpha=0.98`）凸显衰减趋势，均匀基线用**同色半透明无点虚线**（`alpha=0.45`, 无 `marker`）退居背景；
- **消融柱状图严格对称居中 + 加宽柱体**：切忌为右侧参考线数值扩展不对称 `xlim` 把柱群挤偏到左侧！一律用**严格对称 `xlim(-0.85, n - 1 + 0.85)`** 与较宽柱体（`bar_w ≈ 0.84`），将上限参考线数值右对齐置于上虚线**上方**（`va="bottom"`）、下限参考线数值右对齐置于下虚线**下方**（`va="top"`）并配纯白底框；
- **原脚本笔误/随机种子核查 + 160 DPI 目视终验**：移植原绘图脚本时必查数据集子图标签错位（如误把 A 标成 B）及依赖 RNG 调用次序的聚类点数复现，每张图导出 ≥160 DPI PNG 逐像素确认零压线。

### 铁律 6：双视角/双轨迹案例分析设计、单浮动页合排防留白 & `.pptx` 局域汉化
- **定量诊断 `2×2` + 原论文 `.pptx` 局域汉化**：围绕同一典型样本，图 A 用 `2×2` 四维指标呼应 `X.1` 痛点，图 B 复制 `.pptx` 副本仅汉化结构标题（保留节点/文本内英文），严守 ECMA-376 `<a:rPr>` 与 ZIP CRC 校验，macOS PowerPoint `-9074` 沙箱报错时改用 **Keynote 原生导出 PDF** + Ghostscript `bbox` 无损裁边；
- **结构化多步轨迹双案例表同页合排防留白**：若案例分析包含两张带彩色结构标签（`\textcolor[RGB]{...}`）的问答/工具调用轨迹表（标准 `tabular` `p{0.96\textwidth}`，无需 `tabularx`），**将全部正文置于两表之前，并将两表合并进同一个 `\begin{table}[p]` 浮动体（以 `\vspace{14pt}` 间隔）**，彻底消除两表分拆引发的半页留白与 `X.4` 末页孤段。

### 铁律 7：四维文字精修（去黑话、去公众号腔、全区间结论前置、案例与小结讲人话）
- **详见 `references/prose-polish-and-refinement.md`**：
  1. **清零生造黑话**：把“探针 / `Probe`”等别扭词从正文、公式符号及**图表坐标轴**同步清零，统一换为自然学术术语；
  2. **清零公众号浮夸词与 AI 机械报数**：全面剔除“拿下 / 登顶 / 全面刷新 / 呈平缓回落态势 / 抓手 / 赋能”等浮夸词，以及“全部 24 组 / 单调上升阶梯”等 AI 模板腔；
  3. **主结论覆盖全区间不窄化 + 亮出数据质量门槛对比**：例如鲁棒性实验的图注与正文首句须先点明“即便增大噪声，**全部噪声设置下**均优于基线”（勿窄化为只提极端端点）；对比离线学习基线时明确点出“传统方法强依赖高质量标准轨迹，本文仅作基础筛选，低质量样本可由上下文学习能力与策略优化机制（如检索奖励）共同吸收”；
  4. **反过度压缩与反长难句堆叠（把案例与 `X.4` 讲成人话）**：绝不把公式机理压成电报体，也绝不把两道案例分析或 `X.4` 方法总结揉成 170～280 字的超长嵌套定语句——案例解析用短句先用大白话说清原题在算什么/搜什么再讲分步过程，`X.4` 方法回扣拆成两句“先讲采样/建模怎么做，再讲优化/过滤怎么起效”。

### 铁律 8：新增基线文献 100% 在线实查与顶会升级
- 对 `X.3` 新引入的全部对比基线、公开基准、编码器与大语言模型，逐条经 **Crossref / DBLP / OpenAlex / arXiv API** 核实最新状态，将旧预印本升级为正式顶会/顶刊记录，核对作者与页码后写入 `main.bib`，编译确认 **0 `[?]` 缺失引用**。

### 铁律 9：`\FloatBarrier` 锁图、精准填平底部留白与案例图注“零增行结论句”
- **多图小节用 `\FloatBarrier` 防跨节漂移**；通过 Ghostscript + PIL 整页拼图同时排查两类留白：① `\flushbottom` 中段弹性白带；② 大图前 `\FloatBarrier` 导致的页面底部 10%～15% 空白——将本页顶图调至 `1\linewidth` 并在本页末尾自然补充一段有深度的收束剖析（实测微调 3～5 字至版心 `88%–90%` 且绝不溢出至下一页）；
- **案例图注补“一句话结论概括”且严格零增行**：利用图注末行右侧空位补上约 20～26 字核心结论句（“，可见……有效抑制了…… / 引导注意力及时聚焦至……”），兼顾读者速览与版面零波动。

### 铁律 10：Overleaf `waitForFunction` 全量“僵尸行”清零、复杂表实图验收与防影子 `.bib`
- **全页扫描清零 $\le 8$ 字“僵尸行”**：在 Overleaf 终版 PDF 预览中逐页居中滚动并显式 `waitForFunction` 等待每页 `.textLayer` 渲染完毕，全量扫描并收紧所有仅剩 1～8 字的段落末行、列表折行及页首冒号寡行；
- **复杂表格必做 Overleaf 实图截图验收**：对横表、多组长表及合排案例表，**严禁仅凭本地编译或 `.textLayer` 放行**，务必直接截图查看 Overleaf 实际渲染页确认零截断、零错位；
- **增量同步、唯一根 `main.bib` 与非目录上传**：每次精修前必执行 Pull-Before-Push 保留作者线上微调；更新 `main.bib` 后核查文件树**仅根目录存在唯一 `main.bib`**（防误传产生 `chapters/main.bib` 影子副本），并通过 `Clear cache and recompile` 重建 `.bbl` 清零 `[?]`；自动化上传文件使用 `input[type="file"]:not([webkitdirectory])` 避开文件夹选择器，并监听 `a[href*="output.pdf"]` 链接变更确保验收最新产物。

---

## 二、标准 7 步闭环工作流

### 第 1 步：实验方案盘点、删节同步与口径锁死
核对 `0X-xxx.tex`（`X.2` 公式与任务定义）、最新实验数据表、原论文图表与 `.pptx`，确认：① 是否需删去不可复现子任务并反向清 `X.2` 残留；② 默认学生/教师/骨干模型及全量数据集矩阵；③ 企业脱敏与公开数据集口径；④ 新增待核验文献清单。

### 第 2 步：多源在线核验并增补 `main.bib`
经 Crossref / DBLP / OpenAlex / arXiv API 实查并升级全部新增基线、数据集与基座模型文献，同步写入本地与 Overleaf `main.bib`。

### 第 3 步：原图风格矢量重绘、独立脚本归档与双视角案例制图
- 按原论文子目录镜像归档全部 Python 绘图脚本至独立代码文件夹，用 `["Times New Roman", "Songti SC"]` + STIX 重绘全量数据矢量图（同骨架同色配对 + 去点虚线基线 + 0 混排告警），160 DPI PNG 逐像素验收；
- 制作定量漂移诊断 `2×2` 图，并复制原案例 `.pptx` 仅汉化结构标题（保留实体内英文），经 Keynote/PowerPoint + Ghostscript `bbox` 无损裁边验收。

### 第 4 步：撰写 `X.3` 与 `X.4` 正文并打磨出版级表格
先执行 Overleaf Pull-Before-Push；按优秀博士论文体例撰写 `X.3.1`～`X.3.k` 与两段式 `X.4`，配置紧凑单行超参表（`cc|cc`）、统一横表或精致淡灰细线分组主表（`tblBlue!25/55`、独立基线居中、本文全标粗、`\multirow{-2}` 与 `\underline` 排雷）、`\FloatBarrier` 锁图，并同步更新 `毕业论文框架.md`。

### 第 5 步：四维文字精修与图注点睛
通读 `X.3`～`X.4` 完成四轮文字打磨：① 全章与图表坐标轴清零生造黑话（如“探针”）；② 清零公众号词与浮夸修辞；③ 清零 AI 机械组合报数（“全部 24 组 / 单调阶梯”）；④ 展开过度压缩的机理短语讲透人话；为案例图注末行零增行补上“一句话结论概括”。

### 第 6 步：本地编译与整页拼图填平留白
本地 `tectonic` 编译确认 0 Error、0 缺失引用、0 大 `Overfull \hbox`；导出全节 `2×2` 拼图逐页排查 `\flushbottom` 弹性白带与 `\FloatBarrier` 底部留白，通过 `1\linewidth` 图宽与 4～5 行实质收束段精准填平至版心 `88%–90%` 且零溢出。

### 第 7 步：Overleaf 增量同步、实图复核、全页“僵尸行”清零与双端回写
上传新增/更新矢量图（`input[type="file"]:not([webkitdirectory])`）并增量同步 `.tex`（100% 保留作者线上微调）；若改动 `main.bib` 须确认仅根目录存在唯一 `main.bib` 并执行 `Clear cache and recompile` 重建 `.bbl`；监听新 `output.pdf` 完成编译后，对复杂主表直接截图目视验收，并逐页 `waitForFunction` 扫描真实文本层清零全部 $\le 8$ 字“僵尸行”与页首冒号寡行，最终将线上定稿回写同步本地。

---

## 三、深度参考文档

- `X.3` 全子节与 `X.4` 博士论文结构范式、不可复现任务清理、脱敏/公开基准检查表、横置 `sidewaystable` 与精致淡灰细线分组主表双模板及三大 LaTeX 暗坑排雷库：`references/exp-structure-and-tables.md`
- `matplotlib 3.7` 零缺字衬线重绘、原图复刻与独立代码归档、鲁棒性“同骨架同色配对 + 去点虚线”配色、双视角案例图与 Keynote 导出裁边、拼图填白及 Overleaf 防漏扫实战指南：`references/vector-charts-and-page-qa.md`
- 四维文字精修诊所（去生造黑话、去公众号腔、去 AI 机械报数、反过度压缩讲人话）、案例图注零增行结论句与 $\le 7$ 字“僵尸行”全量清零手册：`references/prose-polish-and-refinement.md`
