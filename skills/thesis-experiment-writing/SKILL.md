---
name: thesis-experiment-writing
description: Use when drafting, adapting from published papers, or polishing the performance evaluation and chapter summary sections (X.3 性能验证 and X.4 本章小结) of a Computer Science Master's or PhD thesis — covers cross-section terminology lock with X.2, corporate/platform anonymization & neutral public-dataset framing, exemplary doctoral dataset/baseline/setting templates, coherent subsection sequencing, unified multi-dataset landscape sidewaystable (fixing colortbl+multirow header masking and ulem math-underline crashes), Songti+Times New Roman vector chart re-plotting with zero text collision, Case Study PPTX localization, live multi-API baseline citation upgrades, contact-sheet visual QA for flushbottom whitespace gaps, <4-char short-tail sweeping, and Overleaf pull-before-push sync.
---

# 核心方法章实验评估与小结（`X.3 性能验证` 与 `X.4 本章小结`）撰写、重绘与出版级打磨 (`thesis-experiment-writing`)

面向计算机硕士/博士学位论文**各核心方法章的 `X.3 性能验证` 与 `X.4 本章小结`**全流程撰写、多数据集统一制表、实验矢量图高精汉化重绘、真实基线文献升级以及出版级 LaTeX/Overleaf 版面调优指南。

把已发表顶会论文的 Experiments 与 Conclusion 改写为中文计算机硕博学位论文的 `X.3` 与 `X.4`，最容易在盲审与排版环节翻车的十大硬伤包括：
1. **与 `X.2` 去冗余口径穿帮、脚本笔误照搬**：`X.2` 已剥离原小论文的前置辅助模块，结果 `X.3.2 实施细节` 或 `X.3.x 不同基座适配性` 里却又冒出旧辅助模型，或把原绘图脚本里的缩写笔误（如消融变体名与正文公式下标不一致）原封不动带进学位论文；
2. **敏感实名未脱敏、公开数据集措辞自降可信度**：保留真实企业或商业支付平台实名，缺乏学术隐私合规脚注；在引入开源模拟/生成基准验证可复现性时反复强调“合成数据集”，无端招致盲审专家质疑实验真实性；
3. **主实验与泛化实验拆表冗余**：把私有业务集与公开基准集拆成两张结构完全相同的长表，12～15 个对比方法重复出现两遍、浪费两页版面且难以横向通览；
4. **LaTeX 复杂表格三大隐蔽编译/视觉暗坑**：在 `\usepackage[normalem]{ulem}` 下对含 `$...$` 数学符号的数值使用 `\ul{...}` 触发 `Missing { inserted` 报错；在两行着色表头（`\rowcolor`）首行写 `\multirow{2}` 导致第二行底纹直接**覆盖抹掉表头文字**；把数学下标直接塞进 `\texttt{...}` 或列宽过窄导致单元格出现 `在线测 试`、`模型- 7B` 等丑陋折字；
5. **生硬照搬英文绘图 PDF 导致全章视觉割裂与文字压线**：直接插入原论文 `matplotlib` 英文导出图（字体不统一、标签全英文、参考线数值被横线穿字、双 `y` 轴曲线与标注相互遮挡）；或为在线评估硬画花哨的应用场景示意图喧宾夺主；
6. **实验子节顺序割裂、改题忘同步目录**：把测试同一组 5 个基座模型的“零样本判别分析”与“不同基座适配性分析”中间硬插进消融和参数实验，破坏阅读连贯性；或根据实际实测范围收紧小节标题（如删去未实测的“推理效率”）后忘同步节首导语与总大纲文档；
7. **盲抄旧小论文 `.bib` 带入过期预印本**：直接复制原论文 `sample-base.bib` 中的基线与模型引用，把早已录用顶会/顶刊的工作（如 ICLR/NeurIPS/AAAI/KDD）仍写成 `arXiv preprint` 或漏标卷期页码；
8. **多图小节未加浮动屏障导致跨节漂移**：案例分析连放两张可视化图却未在下一节前加 `\FloatBarrier`，致使第二张案例图漂移到在线评估甚至本章小结之后；
9. **`\flushbottom` 隐蔽中段留白盲区**：仅靠检查文本层末行纵坐标看似“满页”，实则因页底 `\subsubsection` 标题被推至下一页，LaTeX `\flushbottom` 把 3 行空白弹性拉散在页中小标题上下，显得版面松垮难看；
10. **章末小结流于流水账、Overleaf 覆盖手动润色**：`X.4 本章小结` 照搬摘要或仅复述指标数字，缺少向下一章递进阶梯的自然过渡；或编辑前未 Pull-Before-Push 冲掉作者在 Overleaf 上的脱敏与精修改动。

本技能针对上述十大硬伤沉淀了八条实战铁律与 6 步标准工作流。

---

## 一、八条实战铁律（绝不妥协）

### 铁律 1：全章口径零穿帮、全面脱敏与“公开数据集”中性表述
- **与 `X.2` 严格口径锁死**：通篇统一使用学位论文定稿单一方法名（`\oursX{}`），绝不残留原小论文第二昵称；若 `X.2` 已剥离前置辅助模块，则 `X.3` 全节（实施细节、消融变体、基座适配图与正文）一律**零提及旧辅助模块**，并同步修正原绘图脚本中的记号笔误，使其与 `X.2` 公式下标 100% 一致；
- **真实企业/平台全面脱敏 + 合规脚注**：凡涉及真实工业生产数据，须在首次提及处配正式隐私与合规脚注（说明脱敏抽样、移除个人身份标识、隔离服务器合规实验），且全章（含 `X.3.1` 数据集、`X.3.10` 在线评估与表注）统一脱敏为“某/该业务平台”，**完成后全局 `grep` 核验真实企业/产品品牌名 0 命中**；
- **公开基准统一中性命名**：引入开源公开数据集验证跨场景泛化能力时，全章（节首导语、数据集描述、统计表周期列/表题、主实验表表头、效果剖析与本章小结）统一称作**公开数据集**，绝不反复贴上“合成”标签；
- **改题必联动三处**：凡按实测内容精简或调整子节标题/顺序（例如精简未测维度、或将关联度高的“不同基座适配性”紧接“零样本增益分析”排布），必须同步更新 **`.tex` 小节、`X.3` 节首导语以及 `毕业论文框架.md`**。

### 铁律 2：对标优秀博士论文的 `X.3.1` / `X.3.2` 规范骨架与在线评估克制写法
- **`X.3.1 数据集和对比算法`**（详见 `references/exp-structure-and-tables.md`）：
  - `\subsubsection{数据集描述}`：合规脚注 + 1 张单行紧凑统计表（`表 X-2`）+ 按用途编号 `(1)...(k)` 分述微调集、离线集、在线集与公开集，重点交代**按时间先后严格切分**及**零主体重叠防数据泄漏**；
  - `\subsubsection{对比基线方法}`：先用 1 句高度概括大类与数量（切忌在导语里把 12 个基线名加引用全罗列一遍引发 `Overfull \hbox`！），再用 `\begin{itemize}` 逐条简述各基线机理并配实查文献；
- **`X.3.2 实验设置`**：`\subsubsection{评估指标}` 给出领域关键指标的显式数学公式（如 `Recall@K`、`KS`）并解释其在类别极度不均衡业务下的判别意义；`\subsubsection{实施细节}` 用 4 列成对紧凑表（`表 X-3`）汇总全部默认超参数，并交代硬件环境、重复实验次数（均值 $\pm$ 标准差）与最优验证集检查点选择规则；
- **克制的在线评估与两段式 `X.4 本章小结`**：工业在线评估如受安全合规限制，直接以精炼客观文字汇报相对强在线基线的百分比提升即可（无需强画花哨 App 业务流程图）；`X.4 本章小结` 固定采用**两段式**——第 1 段凝练“两大难点 + 两大核心机制 + 离线/公开/在线综合实验结论”，第 2 段以 1 句自然过渡引出下一章在递进阶梯上的新挑战。

### 铁律 3：多数据集主实验合二为一（横置 `sidewaystable`）与三大表格暗坑免疫
- **主实验 + 公开泛化集合表优先**：当 3 个主数据集与 1 个公开泛化集共享同一套对比方法与指标（总列数约 12～15 列）时，优先采用横置整页 **`\begin{sidewaystable}`** 配 `\resizebox{\textwidth}{!}` 合并为**一张统一主实验表（`表 X-4`）**，所有基线只出现一次，保留完整 `均值 ± 标准差`、柔色底纹加粗最优（`\cellcolor{tblWarm}\textbf{...}`）、下划线次优以及底部红字“相对最强基线绝对提升”汇总行；
- **严防三类高频 LaTeX 表格暗坑**（完整代码见 `references/exp-structure-and-tables.md`）：
  1. **严禁对含数学模式的数值用 `ulem` 的 `\ul{...}`**：改用标准 `\underline{16.33$\pm$0.94}`，杜绝 `Missing { inserted` 报错；
  2. **着色多行表头必用 `\multirow{-2}` 放第二行**：当表头两行均带 `\rowcolor{tblBlue!85}` 时，首行对应列留空、第二行写 `\multirow{-2}{*}{\textbf{列标题}}`，彻底杜绝底纹吞字；
  3. **规范 `\texttt` 下标与列宽防微折**：带下标的等宽变体名一律写 `\texttt{w/ MTA}${}_{\mathrm{MLP}}$`；根据渲染结果放宽窄列确保表内全行无 1～2 字丑陋折行。

### 铁律 4：原始真实数据驱动的中文衬线矢量图重绘（零重叠逐像素验收）
- **真数据重绘、绝不直插粗糙英文图**：直接从原实验绘图脚本读取真实数值数组，统一用 `pdf.fonttype = 42`、`mathtext.fontset = "stix"`、`Songti SC`（中文）+ `Times New Roman`（英文与数字）及低饱和协调学术色板重绘为 300 DPI 纯矢量 PDF，共享图例统一置顶居中避免遮挡数据区；
- **四类多子图文字防碰撞硬规矩**（详见 `references/vector-charts-and-page-qa.md`）：
  1. **气泡面积刻度图例**：预留图例标题与最大气泡之间的垂直安全距，避免文字压边；
  2. **带参考线的消融柱状图**：参考线数值统一置于右侧专用留白区并配纯白底框（`bbox=dict(facecolor="white", edgecolor="none")`）防止横线穿字；当柱顶紧贴顶部实线时将柱顶数值内嵌进柱体上端并加白底框；
  3. **双 `y` 轴折线图**：刻意拉错左右两轴 `ylim` 映射区间，确保两条折线及上下标注完全错开零重叠；
  4. **双 `y` 轴分组柱状图参考线**：将左轴基线标签置左上方（`ha="left"`）、右轴基线标签置右下方（`ha="right"`）并加白底框，彻底消除双线标签相撞；
- 每张图生成后均须渲染 ≥160 DPI PNG 逐像素目视验收，发现任何轻微压线立刻重调至零瑕疵。

### 铁律 5：案例可视化 `.pptx` 原稿保护与高精矢量汉化流水线
- 涉及词云、降维轨迹等带可编辑 `.pptx` 源文件的定性案例图时，**先复制到独立工作副本（绝不动原稿）**；
- 仅替换图中英文标注（如 `Normal users → 正常用户`、`Defaulting users → 违约用户`、`User A → 用户 A`），按 ECMA-376 `<a:rPr>` 严格顺序写入 `Times New Roman`（`latin/cs`）+ `Songti SC`（`ea`），经 `method_pptx_toolkit.py audit` 校验 0 错，再由 **PowerPoint 导出原生 PDF → Ghostscript `bbox` 无损裁边 → 160 DPI PNG 验收**。

### 铁律 6：新增基线与基座文献 100% 在线实查与顶会升级
- 切忌直接复制原小论文 `.bib` 中的旧条目！对 `X.3` 新引入的对比基线、公开基准、降维算法及大语言模型基座，逐条经 **Crossref / DBLP / OpenAlex / 官方论文页** 核实最新状态：
  - 将已正式发表的旧预印本（如 arXiv 版 `iTransformer`、`Vicuna`）升级为正式会议/期刊条目（ICLR / NeurIPS / AAAI / KDD / IEEE / JMLR）；
  - 核对完整作者列表、卷号、期号与起止页码后再追加写入 `main.bib`，编译确认 **0 `[?]` 缺失引用**。

### 铁律 7：`\FloatBarrier` 防跨节漂移与整页拼图攻克 `\flushbottom` 隐蔽留白
- **多图小节设浮动屏障**：在包含连续多张案例/实验图的子节末尾（如 `X.3.9` 与 `X.3.10` 之间）插入 `\FloatBarrier`，锁定插图严格落于所属小节而不漂移至后文或本章小结；
- **必做多页拼图视觉质检，专治 `\flushbottom` 中段拉稀空白**：
  - 仅检查文本层末尾纵坐标容易被 LaTeX `\flushbottom` 欺骗（底行看似齐平，实则中间标题上下被硬拉开 2～3 行难看白带）；
  - 将 `X.3`～`X.4` 全部页面通过 Ghostscript + PIL 拼成 `2×2` 或 `3×2` 全景预览图逐页巡检：若某页因下一个 `\subsubsection` 被推至下一页而出现弹性大白带，**微调该页顶图宽度（如 `0.96\linewidth → 1\linewidth`）并精准充实图注或正文 2～3 行实质内容**，填满留白且确认不引发后续页连锁错页。

### 铁律 8：Overleaf Pull-Before-Push、`<4 字` 短尾清零与双端 100% 一致
- **每次修改前必拉取 Overleaf 实时源码**：100% 保留作者在线进行的脱敏替换、表题精简或句式微调，合入本地后再上传覆盖；
- **全章 PDF 文本层清零 `<4 字` 短尾与页首冒号寡行**：在 Overleaf（TeX Live 2022）编译验证 0 Error 后，遍历 `X.3`～`X.4` 全部页面扫描并清零句末 1～4 字短尾行及页首冒号寡行，同时运行本地 `tectonic` 编译复核，确保双端完全同步。

---

## 二、标准 6 步工作流

### 第 1 步：实验资产盘点、口径对齐与结构规划
读取定稿 `0X-xxx.tex`（重点核对 `X.2` 已剥离模块与公式符号）、原论文实验节与附录、实验绘图脚本源码及可编辑案例 `.pptx`，确定：① 哪些小节可顺序归组（如零样本 + 同组基座适配相邻）；② 哪些主实验与公开集表可合并为单张 `sidewaystable`；③ 需脱敏的企业实名与公开数据集口径；④ 需增补核验的新基线文献清单。

### 第 2 步：多源在线核验并增补 `main.bib`
通过 Crossref / DBLP / OpenAlex 实查全部新增基线、数据集与基座模型文献，将过期 arXiv 预印本升级为正式顶会/顶刊记录，统一格式化写入 `main.bib`（本地 + Overleaf 同步）。

### 第 3 步：重绘中文矢量数据图 & 汉化案例 PPTX
- 从原绘图脚本提取精确真实数值，以统一 `Songti SC + Times New Roman` + STIX 学术风格重绘全部实验矢量图（`chX_fig3_*.pdf`～），渲染 160 DPI PNG 逐像素排查并修清参考线穿字、双轴曲线压字等碰撞；
- 复制并高精汉化案例 `.pptx`（保留原稿、严守 ECMA-376 `rPr` 顺序与 `audit` 0 错），经 PowerPoint + Ghostscript `bbox` 无损裁边导出矢量 PDF 并逐像素验收。

### 第 4 步：撰写 `X.3` 与 `X.4` 正文并同步大纲
先拉取 Overleaf 最新 `0X-xxx.tex`；参照优秀博士论文体例撰写 `X.3.1`～`X.3.k` 与两段式 `X.4 本章小结`（含隐私脚注、单行紧凑统计/超参表、合并横置 `sidewaystable` 主表、`\multirow{-2}` 着色表头与 `\underline` 数值次优、`\FloatBarrier` 锁图），同步更新 `毕业论文框架.md` 中改动过的小节标题与顺序。

### 第 5 步：本地编译、整页拼图质检与留白精调
运行本地 `tectonic` 编译核验 0 Error、0 缺失引用、0 大 `Overfull \hbox`；渲染 `X.3`～`X.4` 全页拼图逐页检视：检查横表表头是否遮字、单元格有无丑折、案例图是否跨节漂移、是否存在 `\flushbottom` 弹性大白带，并针对性微调图宽与段落长度填平留白。

### 第 6 步：Overleaf Pull-Before-Push 同步、脱敏复检与短尾清零
全局 `grep` 复核真实企业/平台实名与不妥标签已彻底清零；批量上传全部新矢量 PDF、`main.bib` 与 `0X-xxx.tex` 至 Overleaf 触发 `Recompile`（0 Error、0 `[?]`），遍历 Overleaf PDF 文本层清零全部 `<4 字` 短尾行与页首冒号寡行，最终将定稿同步回本地。

---

## 三、深度参考文档

- `X.3` 全子节与 `X.4` 博士论文结构范式、脱敏/公开数据集检查表、14 列合并横置 `sidewaystable` 模板与 `colortbl+multirow` / `ulem` 排雷库：`references/exp-structure-and-tables.md`
- `Songti SC + Times New Roman` 矢量数据图重绘配方、4 类多子图防碰撞策略、案例 `.pptx` 汉化裁边、`\FloatBarrier` 与拼图填平 `\flushbottom` 留白实战指南：`references/vector-charts-and-page-qa.md`
