# 第 1 章五节结构蓝图、同页着色双表与“人话”机制改写案例库

## 一、第 1 章《绪论》标准五节蓝图

| 节号 | 节标题 | 核心职责 | 篇幅与节奏建议 |
|---|---|---|---|
| 章首 | 章首导语（无编号） | 简洁预告全章脉络，不出现“在第 1.X 节中” | 1 段，3～4 句 |
| `1.1` | 研究背景及意义 | 宏观背景 → 广义核心任务与双维分类 → 同页着色同构双表 → 基础范式介绍 → 任务—方法适配独立成段 → 理论与应用价值 | 含 2 张同页呼应三线表 |
| `1.2` | 研究现状及研究挑战 | `1.2.1` 二维复杂度递进关系（横置四象限图）；`1.2.2～1.2.k` 各任务三段式现状与挑战（末置关键问题图）；`1.2.(k+1)` 小结 | 每小节精炼 3 段 + 1 图，不堆具体基线清单 |
| `1.3` | 研究内容与贡献 | 简洁总起 + `1.3.1～1.3.k` 镜像三段式（问题方法总览 / 两项核心设计人话解析 / 实验验证闭环） | 各子节篇幅均衡，首次方法名高亮 |
| `1.4` | 结构安排 | 1 句导语 + 研究内容总体结构图 + 每章 1 句精炼导航（严防内外查重） | 7 章合计 ~500–600 字，1～2 页内收束 |
| `1.5` | 本章小结 | 简洁回顾背景、核心挑战、研究内容与全文结构，不留残页 | 1 段，6～8 行 |

---

## 二、同页上下并置、柔和着色呼应的同构双表 LaTeX 配方

当任务特点表（`表 1-1`）与基础方法特点表（`表 1-2`）并置在同一 `table` 浮动体中，并用柔和的同类底纹颜色（如浅蓝、浅紫、浅暖黄）一一绑定任务行与适配方法行时，审稿人无需翻页即可在 3 秒内完成跨表映射。

```latex
% 导言区柔和学术底纹色定义（低饱和，黑白打印亦有灰度区分）
\usepackage[table]{xcolor}
\usepackage{hhline}
\usepackage{booktabs,multirow,graphicx,bbding}
\definecolor{tblBlue}{HTML}{EDF3FA}
\definecolor{tblViolet}{HTML}{F3EFFA}
\definecolor{tblWarm}{HTML}{FBF3E8}

\begin{table}[t!]
  \centering
  \setlength{\aboverulesep}{0pt}
  \setlength{\belowrulesep}{0pt}
  \setlength{\extrarowheight}{0pt}
  \caption[四类典型任务的特点]{四类典型任务的特点}
  \label{tab:task-compare}
  \renewcommand{\arraystretch}{1.20}
  \setlength{\tabcolsep}{5pt}
  \resizebox{1\textwidth}{!}{
  \begin{tabular}{>{\centering\arraybackslash}m{1.35cm}|>{\centering\arraybackslash}m{2.55cm}>{\raggedright\arraybackslash}m{3.55cm}>{\raggedright\arraybackslash}m{5.95cm}|>{\centering\arraybackslash}m{1.75cm}>{\centering\arraybackslash}m{1.75cm}>{\centering\arraybackslash}m{1.75cm}}
    \toprule
    \multicolumn{1}{c}{} & \multicolumn{1}{c}{} & \multicolumn{2}{c}{\textbf{结构与形态特征}} & \multicolumn{3}{c}{\textbf{监督与反馈属性}} \\ \cmidrule(lr){3-4} \cmidrule(lr){5-7}
    \multicolumn{1}{c}{} & \multicolumn{1}{c}{} & \multicolumn{1}{c}{形态特征} & \multicolumn{1}{c}{核心挑战} &
      \begin{tabular}[c]{@{}c@{}}存在目标\\标签\end{tabular} &
      \begin{tabular}[c]{@{}c@{}}存在密集\\反馈\end{tabular} &
      \begin{tabular}[c]{@{}c@{}}结果\\可验证\end{tabular} \\ \midrule
    \multirow{8}{*}{\rotatebox[origin=c]{90}{\renewcommand{\arraystretch}{1.0}\begin{tabular}[c]{@{}c@{}}四类典型\\研究任务\end{tabular}}} &
    \cellcolor{tblBlue}\begin{tabular}[c]{@{}c@{}}\rule{0pt}{12pt}任务一\\全称\rule[-5pt]{0pt}{0pt}\end{tabular} &
    \cellcolor{tblBlue}\begin{tabular}[c]{@{}l@{}}\rule{0pt}{12pt}关键特征一；\\关键特征二\rule[-5pt]{0pt}{0pt}\end{tabular} &
    \cellcolor{tblBlue}\begin{tabular}[c]{@{}l@{}}\rule{0pt}{12pt}核心痛点一；\\核心痛点二\rule[-5pt]{0pt}{0pt}\end{tabular} &
    \cellcolor{tblBlue}\CheckmarkBold & \cellcolor{tblBlue}\CheckmarkBold & \cellcolor{tblBlue}\XSolidBrush \\
    \arrayrulecolor{black!30}\hhline{~|---|---}\arrayrulecolor{black}
    % 其余任务行分别应用 tblViolet / tblWarm ...
    \bottomrule
  \end{tabular}
  }

  \vspace{12pt}

  \caption[基础建模与策略优化方法的特点]{基础建模与策略优化方法的特点}
  \label{tab:method-compare}
  % 结构列宽与右侧三列判别列与上表 100% 严格对齐，对应行使用相同 \cellcolor ...
  \vspace{5pt}

  {\footnotesize\color{black!75} 注：表~\ref{tab:task-compare}~与表~\ref{tab:method-compare}~中相同底纹颜色标识四类典型任务与所适配基础方法之间的对应关系。}
\end{table}
```

**排版关键细节**：
1. 必须将 `\aboverulesep` 与 `\belowrulesep` 设为 `0pt`，并用 `\rule{0pt}{12pt}` / `\rule[-5pt]{0pt}{0pt}` 撑开行内上下留白，避免 `\cellcolor` 在横线上下露出难看的白色缝隙；
2. 表格内部浅灰分隔线使用 `\arrayrulecolor{black!30}\hhline{~|---|---}\arrayrulecolor{black}`，避免左侧竖排合并单元格被横线割穿；
3. 上下两张表的列宽定义与右侧三列布尔判别列位置**必须逐毫米对齐**，形成整齐的视觉列线。

---

## 三、`1.2.1` 四象限复杂度递进图（图 1-1）与矢量导入规范

1. **坐标轴与阅读顺序**：
   - 优先选择两个正交且有明确强弱方向的维度（例如纵轴 `交互开放度：被动观测 → 主动闭环交互`，横轴 `轨迹/结构复杂度：单调线性 → 非线性重构`）；
   - 在正文中**先介绍更直觉、更容易被大同行理解的维度**，再介绍偏技术抽象的维度；
   - 坐标轴宜画粗并使用专业箭头与**蓝→红渐变色阶**，在原点附近配简短复杂度标识（如“低 → 中 → 高”），去掉象限之间容易引起误读的杂乱连线。
2. **象限卡片信息结构统一**：
   - 每个象限内部禁止写“第 X 章”，统一用三栏/三行极简结构交代该类任务本质：
     - **输入数据**：该任务实际处理什么数据形态；
     - **模型推理/建模模式**：模型如何逐步处理或交互；
     - **输出目标**：最终产出什么可评估结果。
3. **矢量导出与横置排版**：
   - 在 PowerPoint / Keynote 中调整为横向宽屏比例，**直接另存为/导出为原生 PDF**，再用 `pdfcrop` 精准裁边；
   - 在 LaTeX 中用 `\begin{sidewaysfigure}`（需 `rotating` 宏包）横置全幅排版，保证放大 400% 仍文字锐利、色彩不漂移。

---

## 四、`1.3` 方法首次高亮规范与“晦涩黑话 → 通俗人话”改写案例库

### 1. 方法首次出现高亮规范
每项研究内容 `1.3.k` 第 1 段首次正式引出本文方法时，统一采用**方法简称加粗 + 英文全称缩写对应字母加粗加下划线**格式（与顶会论文一致）：

```latex
本文提出了一种检索增强策略优化方法 \textbf{\oursMethod{}}（\textbf{\underline{R}}etrieval-\textbf{\underline{A}}ugmented \textbf{\underline{P}}olicy \textbf{\underline{O}}ptimization）。
```

### 2. “晦涩黑话 → 通俗人话”改写对照案例库（匿名通用示例）

| 问题类型 | 常见晦涩/堆砌写法（审稿人看不懂） | 推荐“通俗严谨人话”改写（读一遍秒懂） | 改写心法 |
|---|---|---|---|
| **同字重复、因果拗口** | `针对纯在线探索空间受限于基座固有分布而限制强化学习效果上限的问题` | `针对纯在线探索局限于基座模型固有分布、难以突破强化学习能力上限的问题` | 消除 `受限于…而限制…` 重复，改用“局限于……、难以突破……”清晰因果 |
| **长定语堆砌、过程抽象** | `在训练阶段维护步级外部交互经验检索库，在多步循环中依据当前推理状态动态检索相关外部步骤片段，并与模型自主采样交织形成混合策略轨迹` | `在训练阶段将高质量外部交互轨迹拆分为单步经验存入经验库；在多步采样过程中，每步按一定概率依据当前推理历史从库中检索匹配的外部步骤并拼接到上下文中，其余步骤由模型自主生成，由此交替构成混合策略轨迹` | 拆解为“先拆成单步入库 → 每步按概率检索拼接或自主生成 → 交替形成轨迹”三步具体动作 |
| **多概念一口气抛、因果顺序倒置** | `引入基于后续推理熵减量的步级检索奖励以量化外部经验对降低推理不确定性的贡献，并结合检索重要性塑形与检索词元掩码对混合策略梯度进行加权校准` | `先设计步级检索奖励，依据引入外部步骤前后模型推理熵的降低程度量化每次检索带来的正向收益，以区分有效启发与噪声干扰；再针对外部检索词元不参与梯度反传导致的梯度稀疏问题，引入检索重要性塑形机制，按检索词元占比动态补偿模型自主生成词元的重要性采样权重，从而有效提升训练稳定性` | 先讲机制 A 解决什么问题，再由 A 引发的副作用自然引出机制 B，把“为什么需要 B”交代清楚 |
| **系统黑话晦涩难读** | `针对推理接口观测到的真实词元级调用序列，仅在相邻调用严格满足词元前缀包含关系时执行序列合并与公共前缀复用，一旦出现前缀断裂即切分为独立训练样本，避免篡改条件词元所引入的离线策略偏差` | `直接以推理阶段记录的真实词元序列为准，仅当相邻调用满足前缀承接关系时才合并为同一训练序列以复用公共前缀，一旦前缀断开即切分为独立训练样本，从而在保证计算效率的同时，确保训练上下文与采样时完全一致，避免引入离线策略偏差` | 用“前缀承接 / 前缀断开 / 训练上下文与采样时完全一致”替代晦涩的“条件词元篡改” |
| **抽象粒度词汇堆叠** | `将策略梯度损失的聚合从调用样本粒度与全局词元粒度统一提升至完整任务轨迹粒度，先汇总有效词元损失并归一化，再跨轨迹等权平均，消除样本拆分数差异所致梯度偏置` | `不再按拆分样本数或批次总词元数平均，而是先在每条完整轨迹内部，将其全部拆分样本的生成词元损失求和并按该轨迹的总生成词元数取平均，再在批次内对所有完整轨迹等权平均，使每条轨迹无论被拆分为多少段、总长度如何都享有同等权重` | 先否定两种旧做法，再用两步自然语言把数学公式口语化但不失严谨地翻译出来 |
