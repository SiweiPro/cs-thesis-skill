# 实验章节（`X.3` & `X.4`）博士论文体例、脱敏口径与出版级三线表排雷库

## 一、全节口径对齐、企业脱敏与公开基准中性化检查表

在动笔撰写 `X.3 性能验证` 前，必须逐项对照下表完成前置口径核查，彻底避免盲审硬伤：

| 核查维度 | 常见翻车写法 | 推荐博士论文写法 |
|---|---|---|
| **与 `X.2` 去冗余模块同步** | `X.2` 已剥离前置辅助模型，`X.3.2` 实施细节或 `X.3.x` 基座适配实验里仍大谈“默认选用某大模型作重编程模块” | 彻底删去已剥离模块的全部参数、图题与对比分支；基座适配实验直接围绕保留的演化/策略主干模型展开，与 `X.2` 100% 一致 |
| **原绘图脚本笔误清洗** | 直接照搬原代码里的变体名（如把适配器 `MTA` 误拼成 `MTF`，或用 `NTP` 与正文 `NTeP` 符号不符） | 逐一核对正文公式下标与模块简称，统一修正为与 `X.2` 逐字对齐的变体记号（如 `w/o NTeP`、`w/ MTA${}_{\mathrm{MLP}}$`） |
| **真实企业/平台全面脱敏** | 正文或在线评估中出现真实公司/产品品牌名，且缺乏数据合规声明 | 统一脱敏为“某业务平台 / 该支付平台”，在首次引入处配标准隐私合规脚注（规范脱敏抽样、移除全部个人身份标识、隔离服务器合规运行）；成稿后全目录 `grep` 品牌关键词确认 0 命中 |
| **公开基准中性表述** | 引入开源模拟/生成基准时在导语、表题、表头、正文和小结里反复强调“公开合成数据集” | 全章统一称作**公开数据集**（周期列写 `全周期`），既保持事实准确又避免无端削弱盲审信任感 |
| **子训练任务 & 数据集/指标严守边界** | 把并行的多类训练任务称作“两条训练路线”；把主表/消融图中的 10 列具体基准误称作“全部 10 项评测指标” | 并行训练设定统一称**“子训练任务”**；具体测试基准一律称**“$K$ 个评测数据集”**，“评估指标”仅用于准确率、解决率、F1、策略熵等度量维度 |
| **主表表头极简中文 & 缩写全称释义** | 表头顶层任务名塞满英文和括号；基座行造“纯推理起点”生硬词；分组横幅写冗长的“基于 XXX 的优化方法”；列头用 `DS-B` 等缩写却不在表题写全称 | 顶层分组只写纯净中文任务名；未微调行直写 `基座模型`；分组横幅直写 `XXX 骨架模型`；表中一切缩写数据集名必须在表题中显式写出完整英文全称，并剔除冗余评测口径赘语 |
| **不可复现数据果断删节并反向清 `X.2`** | 原小论文中的私有工业数据集已无法获取新数据，删掉了 `X.3.x` 对应小节，却在 `X.2.1` 任务定义和 `X.2.5` 损失函数末尾残留“及工业节点分类任务” | 凡因数据不可复现删去原论文子任务并收紧 `X.3.3` 为简洁的 **`效果评估`** 时，必须反向 `grep` 并清理 `X.2.1` / `X.2.5` 对应残留句，同步刷新 `毕业论文框架.md` |
| **小节标题与顺序同步** | 精简未实测维度（如改为“词元开销评估”）或将关联实验归组调序（如“零样本增益 → 不同基座适配 → 模块消融 → 参数敏感性”），却忘了改节首导语和大纲 | 一处调序/改名，三处同步：`chapters/0X-xxx.tex` 小节、`X.3` 节首导语、`毕业论文框架.md` |
| **在线评估克制呈现** | 为受保密政策限制的在线评估强行塞入一张装饰性业务 App 界面图 | 参照优秀博士论文范式，纯以凝练客观文字交代新增样本规模、真实正样本率及相对强基线的相对百分比提升，专业克制 |

---

## 二、LaTeX 实验表格三大高频暗坑与标准出版级模板

### 暗坑 1：`ulem` 的 `\ul{...}` 包裹含数学符号的数值触发编译崩溃
- **报错现象**：许多高校模板加载了 `\usepackage[normalem]{ulem}` 并定义 `\useunder{\uline}{\ul}{}`；若在主实验表里写 `\ul{16.33$\pm$0.94}`，XeLaTeX / `tectonic` 会直接报 `error: Missing { inserted` 中断编译；
- **标准解法**：表格内带 `$\pm$` 的次优数值一律使用原生 `\underline{16.33$\pm$0.94}`，跨 XeLaTeX / `tectonic` / Overleaf 100% 稳定。

### 暗坑 2：`colortbl` 着色两行表头 + `\multirow{2}` 导致文字被底纹抹掉！
- **翻车现象**：在两行浅蓝底纹表头中写：
  ```latex
  \rowcolor{tblBlue!85}
  \multirow{2}{*}{\textbf{方法类别}} & \multirow{2}{*}{\textbf{对比方法}} & \multicolumn{3}{c|}{\textbf{数据集 A}} \\
  \rowcolor{tblBlue!85}
  & & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} \\
  ```
  编译后第 2 行的 `\rowcolor{tblBlue!85}` 会在最后绘制，直接把第 1 行向下跨越的 `方法类别` 与 `对比方法` **全部盖白/抹掉**！
- **标准解法**：首行左两列留空，把负跨度 `\multirow{-2}{*}` 放在第 2 行，确保文字在底纹填充之后绘制：
  ```latex
  \toprule
  \rowcolor{tblBlue!85}
  & & \multicolumn{3}{c|}{\textbf{数据集 A}} & \multicolumn{3}{c}{\textbf{数据集 B（公开数据集）}} \\
  \cmidrule(lr){3-5}\cmidrule(lr){6-8}
  \rowcolor{tblBlue!85}
  \multirow{-2}{*}{\textbf{方法类别}} & \multirow{-2}{*}{\textbf{对比方法}} & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} \\
  \midrule
  ```

### 暗坑 3：`\texttt` 嵌套数学下标、窄列微折与粗黑隔线泛滥
- **报错/丑折现象**：写 `\texttt{w/ MTA$_{\mathrm{MLP}}$}` 易触发字体/数学模式嵌套异常；固定列宽 `m{2.6cm}` 分配过紧会使超参表里出现单字折行（如 `率`/`度`/`数` 折到下一行）；分组主实验表里堆砌过多粗黑 `\midrule` 与竖线 `|` 会显得拥挤生硬；
- **标准解法**：
  1. 等宽下标写作 `\texttt{w/ MTA}${}_{\mathrm{MLP}}$`（用空基底 `{}` 承接下标）；
  2. 4 列成对超参数表优先使用 **`@{ }cc|cc@{ }` 自适应列宽**配合 `\resizebox{\textwidth}{!}`，天然消灭所有单元格单字折行；
  3. 分组主实验表去掉首列右侧粗黑竖线，以极细淡灰隔线分隔设置块与分组块（`!{\color{black!22}\vrule width 0.4pt}` 与 `\arrayrulecolor{black!20}\midrule[0.35pt]\arrayrulecolor{black}`），通透雅致。

### 暗坑 4：超过 20 行的长表误塞进横置 `sidewaystable` 导致切边，或对中高度图表盲目用 `[p]` 造成孤立半空页
- **翻车现象**：① 在 `sidewaystable` 中使用 `\resizebox{\textwidth}{!}` 仅约束横版宽（$\approx 22\text{ cm}$）而不限横版高（$\approx 15\text{ cm}$），25～35 行长表编译 0 Error 却会把表题与末行惨遭切出页边；② 反之，若某张竖版主表或 `4×2` 动态图实际仅占版心 65%～78%，盲目使用 `[p]` 会强迫它独占整页、把正文硬生生推到前后页造成视觉断裂；
- **标准解法**：凡行数 $> 20$ 且数据列为短数值的主实验表，一律改用**模板 C（正常竖版分组横幅主表）**；若表高或图高可收紧至版心 65%～78%（如主表调紧行距、动态图用 `figsize=(12.2, 8.15)`），优先改用 **`[t!]` 置顶与下方 10～15 行正文混排同页**，仅在确实接近满页（$\ge 85\%$）时才使用 `[p]`。

---

## 三、三类出版级主实验表与双案例合排标准模板

### 模板 A：四数据集统一横置主实验表（`sidewaystable`，14 列）

将 3 个真实业务集与 1 个公开数据集（共 14 列）合并为一张横置整页表，13 个方法只出现一次，横向通览对比极具说服力：

```latex
\begin{sidewaystable}
  \centering
  \scriptsize
  \caption[本文方法与对比基线在四个数据集上的效果评估（\%）]{本文方法与对比基线在三个真实业务数据集（Dataset-S/M/L）及公开数据集（Public-D）上的效果评估（均值 $\pm$ 标准差，\%）：最优结果以底纹加粗标示，次优结果以下划线标示。}
  \label{tab:exp-main}
  \setlength{\aboverulesep}{0pt}
  \setlength{\belowrulesep}{0pt}
  \renewcommand{\arraystretch}{1.22}
  \setlength{\tabcolsep}{2.6pt}
  \resizebox{\textwidth}{!}{
  \begin{tabular}{@{}c|l|ccc|ccc|ccc|ccc@{}}
    \toprule
    \rowcolor{tblBlue!85}
    & & \multicolumn{3}{c|}{\textbf{Dataset-S（60 天）}} & \multicolumn{3}{c|}{\textbf{Dataset-M（90 天）}} & \multicolumn{3}{c|}{\textbf{Dataset-L（90 天）}} & \multicolumn{3}{c}{\textbf{Public-D（公开数据集）}} \\
    \cmidrule(lr){3-5}\cmidrule(lr){6-8}\cmidrule(lr){9-11}\cmidrule(lr){12-14}
    \rowcolor{tblBlue!85}
    \multirow{-2}{*}{\textbf{方法类别}} & \multirow{-2}{*}{\textbf{对比方法}} & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} & \textbf{AUC} & \textbf{Recall@10} & \textbf{KS} \\
    \midrule
    \multirow{2}{*}{\makecell{通用序列\\建模方法}}
    & Baseline-1\cite{ref1} & 55.27$\pm$0.69 & 13.86$\pm$0.41 & 10.74$\pm$1.11 & 56.14$\pm$0.79 & 14.01$\pm$1.32 & 10.33$\pm$0.69 & 59.10$\pm$0.47 & 18.08$\pm$0.74 & 13.81$\pm$0.84 & 66.82$\pm$0.53 & 21.37$\pm$0.64 & 38.24$\pm$0.71 \\
    & Baseline-2\cite{ref2} & 56.19$\pm$0.66 & 14.35$\pm$0.71 & 10.81$\pm$1.86 & 57.10$\pm$0.70 & \underline{16.33$\pm$0.94} & 10.28$\pm$0.45 & \underline{60.52$\pm$0.29} & \underline{19.89$\pm$0.55} & \underline{15.66$\pm$0.55} & \underline{72.60$\pm$0.34} & 27.90$\pm$0.46 & 50.30$\pm$0.52 \\
    \midrule
    \textbf{本文方法} & \textbf{Ours} & \cellcolor{tblWarm}\textbf{68.93$\pm$0.21} & \cellcolor{tblWarm}\textbf{24.88$\pm$0.50} & \cellcolor{tblWarm}\textbf{26.79$\pm$0.50} & \cellcolor{tblWarm}\textbf{70.28$\pm$0.55} & \cellcolor{tblWarm}\textbf{26.02$\pm$0.65} & \cellcolor{tblWarm}\textbf{29.45$\pm$1.57} & \cellcolor{tblWarm}\textbf{70.98$\pm$0.21} & \cellcolor{tblWarm}\textbf{28.59$\pm$0.29} & \cellcolor{tblWarm}\textbf{30.34$\pm$0.45} & \cellcolor{tblWarm}\textbf{78.80$\pm$0.23} & \cellcolor{tblWarm}\textbf{36.20$\pm$0.31} & \cellcolor{tblWarm}\textbf{59.60$\pm$0.45} \\
    \midrule
    \multicolumn{2}{c|}{\textbf{相对最强基线绝对提升}} & \textcolor{deepLightRed}{\textbf{+11.10}} & \textcolor{deepLightRed}{\textbf{+8.93}} & \textcolor{deepLightRed}{\textbf{+13.90}} & \textcolor{deepLightRed}{\textbf{+11.46}} & \textcolor{deepLightRed}{\textbf{+9.69}} & \textcolor{deepLightRed}{\textbf{+15.74}} & \textcolor{deepLightRed}{\textbf{+10.46}} & \textcolor{deepLightRed}{\textbf{+8.70}} & \textcolor{deepLightRed}{\textbf{+14.68}} & \textcolor{deepLightRed}{\textbf{+6.20}} & \textcolor{deepLightRed}{\textbf{+5.42}} & \textcolor{deepLightRed}{\textbf{+6.18}} \\
    \bottomrule
  \end{tabular}
  }
\end{sidewaystable}
```

### 模板 B：多骨架分组递进主实验表（竖置单页，精致细淡灰线 + 差异化对齐 + 本文结果全标粗）

适用于“上方独立基线 + 下方多类骨架模型（每类含原始骨干 + 淡蓝底纹多级递进变体 + 本文完整方法）”的主实验结构，彻底解决黑线过多、对齐不协调与下划线杂乱问题：

```latex
\begin{table}[t]
  \centering
  \scriptsize
  \caption[本文方法与对比基线及不同策略优化变体的效果评估（\%）]{本文方法与对比基线及不同策略优化变体在四个公开数据集上的传导式与归纳式效果评估（均值 $\pm$ 标准差，\%）：淡蓝底纹区域展示不同骨架模型分别结合多轮推理（\texttt{+ Reasoning}）、离线监督微调（\texttt{+ SFT}）、均匀在线蒸馏（\texttt{+ OPD}）及本章完整方法（\texttt{+ Ours}）后的性能对比。}
  \label{tab:exp-grouped-main}
  \setlength{\aboverulesep}{0pt}
  \setlength{\belowrulesep}{0pt}
  \renewcommand{\arraystretch}{1.18}
  \setlength{\tabcolsep}{3.0pt}
  \resizebox{\textwidth}{!}{
  \begin{tabular}{@{}lcccc!{\color{black!22}\vrule width 0.4pt}cccc@{}}
    \toprule
    \rowcolor{tblBlue!85}
    & \multicolumn{4}{c!{\color{black!22}\vrule width 0.4pt}}{\textbf{传导式设置（Transductive）}} & \multicolumn{4}{c}{\textbf{归纳式设置（Inductive）}} \\
    \arrayrulecolor{black!22}\cmidrule(lr){2-5}\cmidrule(lr){6-9}\arrayrulecolor{black}
    \rowcolor{tblBlue!85}
    \multicolumn{1}{c}{\multirow{-2}{*}{\textbf{对比方法}}} & \textbf{DS-1} & \textbf{DS-2} & \textbf{DS-3} & \textbf{DS-4} & \textbf{DS-1} & \textbf{DS-2} & \textbf{DS-3} & \textbf{DS-4} \\
    \midrule
    % 上方独立基线方法名统一居中（\multicolumn{1}{c}）
    \multicolumn{1}{c}{Baseline-1\cite{ref1}} & 66.69$\pm$2.00 & 48.81$\pm$1.10 & 71.47$\pm$4.00 & 56.72$\pm$0.70 & 53.41$\pm$2.50 & 37.90$\pm$2.40 & 57.75$\pm$7.10 & 55.21$\pm$1.00 \\
    \arrayrulecolor{black!20}\midrule[0.35pt]\arrayrulecolor{black}
    \multicolumn{1}{c}{$\mathrm{LLM}_{\mathrm{zero}}$\cite{ref2}} & 24.18 & 7.99 & 33.68 & 30.30 & 17.73 & 10.08 & 32.26 & 38.21 \\
    \arrayrulecolor{black!20}\midrule[0.35pt]\arrayrulecolor{black}
    % 下方骨架模型块保持左对齐 + \quad 缩进层次，两阶淡蓝底纹，本文结果全标粗、不加杂乱下划线
    Backbone-A\cite{ref3} & 66.06$\pm$0.10 & 56.73$\pm$0.04 & 85.81$\pm$0.20 & 63.13$\pm$0.50 & 47.80$\pm$0.80 & 42.01$\pm$0.50 & 74.10$\pm$0.20 & 60.96$\pm$0.20 \\
    \rowcolor{tblBlue!25}
    \quad + Reasoning & 73.44$\pm$0.22 & 62.17$\pm$0.71 & 88.36$\pm$0.33 & 69.45$\pm$0.67 & 56.11$\pm$0.07 & 47.62$\pm$0.38 & 79.27$\pm$1.20 & 67.61$\pm$1.87 \\
    \rowcolor{tblBlue!25}
    \quad + SFT & 82.27$\pm$0.89 & 69.30$\pm$0.69 & 90.99$\pm$0.95 & 78.09$\pm$0.67 & 66.48$\pm$0.99 & 54.80$\pm$1.14 & 84.45$\pm$0.41 & 76.68$\pm$1.96 \\
    \rowcolor{tblBlue!25}
    \quad + OPD & 84.00$\pm$0.54 & 71.45$\pm$1.05 & 92.00$\pm$0.42 & 81.36$\pm$0.75 & 68.54$\pm$0.97 & 57.04$\pm$0.46 & 85.67$\pm$0.90 & 80.14$\pm$2.07 \\
    \rowcolor{tblBlue!55}
    \quad \textbf{+ Ours（本文）} & \textbf{89.62$\pm$1.03} & \textbf{76.88$\pm$0.75} & \textbf{93.02$\pm$0.67} & \textbf{87.19$\pm$1.07} & \textbf{74.32$\pm$0.59} & \textbf{62.22$\pm$0.99} & \textbf{89.67$\pm$0.63} & \textbf{86.53$\pm$1.11} \\
    \bottomrule
  \end{tabular}
  }
\end{table}
```

### 模板 C：多基座短数值长表（25～35 行 → 正常竖版单页分组横幅主表，彻底免疫 `sidewaystable` 纵高截断）

将最左侧“类别/基座”列改造为横跨整表的浅灰分组横幅行（`\rowcolor{black!6}\multicolumn{12}{c}`），用半角括号 `(+6.3)` 紧缩最右均值增幅列，竖版单页舒展居中：

```latex
\begin{table}[p]
  \centering
  \scriptsize
  \caption[本文方法与对比基线在两类任务共 10 个公开数据集上的效果评估（\%）]{本文方法与对比基线在两类任务共 10 个公开数据集上的效果评估（\%）：各基座组内最优以加粗标示、次优以下划线标示，最右列括号内数值标注相对同基座基础算法的平均绝对变化。}
  \label{tab:exp-portrait-banner}
  \setlength{\aboverulesep}{0pt}
  \setlength{\belowrulesep}{0pt}
  \renewcommand{\arraystretch}{1.24}
  \setlength{\tabcolsep}{2.8pt}
  \resizebox{\textwidth}{!}{
  \begin{tabular}{@{}l!{\color{black!22}\vrule width 0.4pt}ccccc!{\color{black!22}\vrule width 0.4pt}ccccc!{\color{black!22}\vrule width 0.4pt}c@{}}
    \toprule
    \rowcolor{tblBlue!85}
    & \multicolumn{5}{c!{\color{black!22}\vrule width 0.4pt}}{\rule{0pt}{10.5pt}\textbf{任务一（Metric-1）}\rule[-3.5pt]{0pt}{0pt}} & \multicolumn{5}{c!{\color{black!22}\vrule width 0.4pt}}{\textbf{任务二（Metric-2）}} & \\
    \arrayrulecolor{black!22}\cmidrule(lr){2-6}\cmidrule(lr){7-11}\arrayrulecolor{black}
    \rowcolor{tblBlue!85}
    \multicolumn{1}{c!{\color{black!22}\vrule width 0.4pt}}{\multirow{-2}{*}{\textbf{对比方法}}} & \rule{0pt}{9.5pt}\textbf{D1}\rule[-3.5pt]{0pt}{0pt} & \textbf{D2} & \textbf{D3} & \textbf{D4} & \textbf{D5} & \textbf{D6} & \textbf{D7} & \textbf{D8} & \textbf{D9} & \textbf{D10} & \multirow{-2}{*}{\textbf{平均分}} \\
    \midrule
    \rowcolor{black!6}
    \multicolumn{12}{c}{\rule{0pt}{9.5pt}\textbf{基于 Backbone-A 的单步 / 多步强化学习方法}\rule[-3pt]{0pt}{0pt}} \\
    \arrayrulecolor{black!18}\midrule[0.35pt]\arrayrulecolor{black}
    Base-RL\cite{ref1} & 20.0 & 13.3 & \textbf{72.0} & 86.0 & 81.0 & 7.3 & 39.0 & 36.3 & 15.2 & 36.8 & 40.7 (基线) \\
    \arrayrulecolor{black!15}\midrule[0.3pt]\arrayrulecolor{black}
    Strong-RL\cite{ref2} & \underline{23.3} & \underline{20.0} & \underline{71.4} & 85.0 & \underline{82.5} & \underline{15.8} & \underline{42.4} & \underline{43.7} & \underline{18.7} & \underline{43.2} & \underline{43.7} ($+3.0$) \\
    \rowcolor{tblBlue!35}
    \textbf{Ours（本文）} & \textbf{24.5} & \textbf{24.8} & \textbf{72.0} & \textbf{87.2} & \textbf{82.8} & \textbf{18.0} & \textbf{45.8} & \textbf{48.9} & \textbf{20.5} & \textbf{45.9} & \textbf{47.0} \textcolor{deepLightRed}{\textbf{(+6.3)}} \\
    \bottomrule
  \end{tabular}
  }
\end{table}
```

### 模板 D：双案例结构化多步轨迹表同浮动页合排（消除半页留白与 `X.4` 孤段）

当案例分析需展示两张结构化推理/工具调用轨迹表时，若拆作两张独立浮动表，极易在第一张表下方形成半页空白并把 `X.4 本章小结` 末段顶成孤页。标准做法：**先写完案例分析全部正文，再将两张表合并放入同一个 `\begin{table}[p]`（以 `\vspace{14pt}` 间隔）**，使用原生 `tabular` 的 `p{0.96\textwidth}` + `\textcolor[RGB]{...}` 彩色结构标签（无需 `tabularx`，兼容 `tectonic` 与 Overleaf TeX Live 2022）：

```latex
\begin{table}[p]
  \centering
  \scriptsize
  \caption[任务一多步推理案例分析]{任务一多步推理案例分析：……}
  \label{tab:exp-case-1}
  \setlength{\aboverulesep}{0pt}\setlength{\belowrulesep}{0pt}
  \renewcommand{\arraystretch}{1.10}\setlength{\tabcolsep}{6pt}
  \begin{tabular}{@{}p{0.96\textwidth}@{}}
    \toprule
    \rowcolor{tblBlue!85} \textbf{测试样本（任务一数据集）} \\
    \midrule
    \textbf{问题}：... \quad \textbf{标准答案}：... \\
    \arrayrulecolor{black!20}\midrule[0.35pt]\arrayrulecolor{black}
    \rowcolor{tblBlue!25} \textbf{本文方法独立多步推理轨迹} \\
    \arrayrulecolor{black!20}\midrule[0.35pt]\arrayrulecolor{black}
    \textcolor[RGB]{160,35,25}{\texttt{<think>}} ... \textcolor[RGB]{160,35,25}{\texttt{</think>}} \\
    \textcolor[RGB]{1,94,114}{\texttt{<tool>}} ... \textcolor[RGB]{1,94,114}{\texttt{</tool>}} \\
    \textcolor[RGB]{125,82,15}{\texttt{<result>}} ... \textcolor[RGB]{125,82,15}{\texttt{</result>}} \\
    \textcolor[RGB]{25,115,65}{\texttt{<answer>}} ... \textcolor[RGB]{25,115,65}{\texttt{</answer>}} \\
    \bottomrule
  \end{tabular}

  \vspace{14pt}

  \caption[任务二多步推理案例分析]{任务二多步推理案例分析：……}
  \label{tab:exp-case-2}
  % 同样结构的第二张轨迹表，双表合计占满 ~88%-92% 单页，零留白！
\end{table}
```

### 模板 E：单案例超长程真实轨迹满页表（数十轮交互全流程呈现 + 窄评述宽思考黄金列宽）

当案例源自数十轮（如 60～80 轮）的真实代码修复或复杂沙箱长程日志时，单表即可撑满一页（~92% 高度），须遵循四条实战细则：
1. **选例理由前置（基线失败 vs 本文成功）**：在案例分析导语中明确交代所选样本**在原始基线下求解失败、而在引入本文方法后成功通过全部测试**，大幅强化案例对比说服力；
2. **完整轮次脉络 + `...` 简略常规步骤**：从原始 trace 日志按时间顺序完整保留首探、复现脚本构建、首轮修改、暴露隐藏回归故障、根因重构、全量回归通过与清理提交等全部关键节点，仅把重复过渡步简写为 `...`；
3. **窄评述（`0.16\textwidth`）、宽思考（`0.68\textwidth`）黄金列宽**：切忌把最右“阶段评述”列写宽写长抢占空间！将其收窄至 `0.16\textwidth`（9～11 字精炼短评），把主体 `0.68\textwidth` 全部留给 `<think>` 代表性思考过程与工具操作，信息密度与可读性拉满；
4. **缺字字符防方框清洗**：真实开源仓库 trace 中若夹杂 LaTeX 中英默认字体不支持的生僻符号（如日文假名等），转为等价罗马音或通用记号防止 PDF 渲染出空白方框。

```latex
\begin{table}[p]
  \centering
  \scriptsize
  \caption[超长程求解案例一：某项目 74 轮完整交互轨迹]{超长程求解案例一（全过程 74 轮）：覆盖探索、复现、试错、全量回归排雷、根因修复及提交全流程（常规步骤以 \texttt{...} 简略）。}
  \label{tab:exp-case-long}
  \setlength{\aboverulesep}{0pt}\setlength{\belowrulesep}{0pt}
  \renewcommand{\arraystretch}{0.88}\setlength{\tabcolsep}{3.8pt}
  \resizebox{\textwidth}{!}{
  \begin{tabular}{@{}>{\centering\arraybackslash}p{0.11\textwidth}>{\raggedright\arraybackslash}p{0.68\textwidth}>{\raggedright\arraybackslash}p{0.29\textwidth}>{\raggedright\arraybackslash}p{0.16\textwidth}@{}}
    \toprule
    \rowcolor{tblBlue!85}
    \multicolumn{4}{p{1.28\textwidth}}{\rule{0pt}{10pt}\textbf{案例一：超长程多轮求解完整轨迹（总交互 74 轮；最终全量测试通过）}\rule[-3pt]{0pt}{0pt}} \\
    \midrule
    \rowcolor{tblBlue!25}
    \multicolumn{4}{p{1.28\textwidth}}{\rule{0pt}{9pt}\textbf{任务描述}：简述核心缺陷与验证约束……\rule[-2.5pt]{0pt}{0pt}} \\
    \arrayrulecolor{black!22}\midrule[0.45pt]\arrayrulecolor{black}
    \rowcolor{black!6}
    \rule{0pt}{9.5pt}\textbf{轮次 / 动作}\rule[-3pt]{0pt}{0pt} & \textbf{代表性思考过程（\texttt{<think>}）与工具操作} & \textbf{环境观测结果} & \textbf{阶段评述} \\
    \arrayrulecolor{black!20}\midrule[0.35pt]\arrayrulecolor{black}
    第 1–9 轮\\ \textcolor[RGB]{55,95,135}{\textbf{Explore}} & \textcolor[RGB]{160,35,25}{\texttt{<think>}} 关键推理思考片段…… \textcolor[RGB]{160,35,25}{\texttt{</think>}} \newline \texttt{search / view ...} & 定位核心模块与关键文件行号。 & 摸清结构定位核心类。 \\
    \arrayrulecolor{black!14}\midrule[0.28pt]\arrayrulecolor{black}
    第 10–19 轮\\ \textcolor[RGB]{100,100,100}{\textbf{...}} & \texttt{...}（过渡探索步骤简略说明） & 梳理多条调用路径。 & 串联核心执行路径。 \\
    \bottomrule
  \end{tabular}
  }
\end{table}
```

---

## 四、高分博士论文 `X.3.1`、`X.3.2`、`X.3.3` 与 `X.4` 写作范式

1. **`X.3.1` 对比基线导语防 `Overfull \hbox`**：
   - 错误示范：在 `itemize` 之前又用括号把 12 个基线英文名和 `\cite{...}` 全部塞成一句超长段落，既与下方列表重复又极易撑爆行宽；
   - 推荐写法：`为全面衡量本文方法的性能优势，实验选取了三大类共 12 种具有代表性的对比基线方法，涵盖 6 种通用序列建模方法、3 种领域专用方法以及 3 种面向序列的大语言模型方法。各对比基线的核心机理简介如下：` 随后在 `itemize` 中逐项配引。
2. **`X.3.3` 效果评估三点式深度归因**：
   - （1）整体领先幅度与真实/公开双场景泛化印证（报平均绝对提升与代表性数据集绝对得分）；
   - （2）剖析某类代表性基线（如常规静态微调大模型）表现次优的底层机理原因；
   - （3）揭示关键任务维度（如观测跨度从 60 天扩至 90 天）拉长时本文方法优势进一步放大的趋势证据。
3. **`X.4 本章小结` 两段式承上启下骨架**：
   - **第 1 段（本章闭环收束）**：`针对 <任务类型> 中普遍存在的 <难点一> 与 <难点二> 两项核心瓶颈，本章提出了 <方法全称与简称>。在方法层面，首先通过 <机制一>……；同时，设计了 <机制二>……。在 <离线/公开/在线数据集> 上的系统性能验证表明，该方法在全部指标上大幅超越 <N> 种对比基线，并在 <开销/零样本/跨基座/可解释性/在线部署> 维度展现出显著优势。`
   - **第 2 段（递进阶梯自然过渡）**：`尽管 <本章方法> 有效攻克了 <本阶假设> 下的策略优化难题，但在现实复杂生态中，<揭示下一阶放宽的假设与新耦合挑战>。围绕这一更为复杂的第 <k+1> 阶长程任务，下一章将进一步探索 <下一章方法主题>。`
