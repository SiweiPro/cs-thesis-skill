# 方法章紧凑表格、中文算法块、浮动体防阻塞与矢量图制作规范

## 一、出版级紧凑单行表格 LaTeX 配方（提示模板表 / 符号表通用）

在核心方法章中，提示词模板表或数学符号表如果用默认 `\normalsize` + 宽松列宽，极易在单元格第 2 行多折出 1～4 个孤字（如 `词。`、`注）。`），显得拖沓臃肿。统一采用以下紧凑美学配方：

```latex
\begin{table}[htbp]
  \centering
  \small
  \caption[动态微调阶段演化预测提示模板结构示例]{动态微调阶段演化预测提示模板结构示例}
  \label{tab:method-prompt}
  \setlength{\aboverulesep}{0pt}
  \setlength{\belowrulesep}{0pt}
  \renewcommand{\arraystretch}{1.18}
  \setlength{\tabcolsep}{7pt}
  \resizebox{1\textwidth}{!}{
  \begin{tabular}{>{\centering\arraybackslash}m{2.5cm}>{\raggedright\arraybackslash}m{11.7cm}}
    \toprule
    \rowcolor{tblBlue!85}
    \rule{0pt}{11pt}\textbf{模板字段}\rule[-4pt]{0pt}{0pt} & \textbf{提示内容与变量槽位说明} \\
    \midrule
    \rule{0pt}{11pt}\textbf{任务目标}\rule[-4pt]{0pt}{0pt} & 综合长期行为模式与近期事件，预测下一窗口趋势并输出五个关键词。 \\
    \arrayrulecolor{black!18}\midrule\arrayrulecolor{black}
    \rule{0pt}{11pt}\textbf{长期历史模式}\rule[-4pt]{0pt}{0pt} & 预留占位符 \texttt{<EOS>}（经词嵌入层后替换为输入记忆词元 $\hat{\mathbf{m}}_{i-1} \in \mathbb{R}^{D}$）。 \\
    \arrayrulecolor{black!18}\midrule\arrayrulecolor{black}
    \rule{0pt}{11pt}\textbf{当前时间戳}\rule[-4pt]{0pt}{0pt} & 填入第 $i$ 个时间窗口末笔事件的发生时刻 $t_i = \texttt{lastTime}(\mathcal{S}_i)$。 \\
    \bottomrule
  \end{tabular}
  }
\end{table}
```

**四个关键审美细节**：
1. `\small` 字号 + `\resizebox{1\textwidth}{!}` 满版心宽度，两侧与正文严格齐平；
2. `\aboverulesep=0pt` / `\belowrulesep=0pt` 搭配 `\rule{0pt}{11pt}...\rule[-4pt]{0pt}{0pt}`，彻底消除 `\rowcolor` 表头色块上下白缝；
3. 表头柔和底纹（`tblBlue!85`）与第 1 章双表色系呼应，数据行之间用极轻浅灰线（`black!18`）做弱分隔；
4. 渲染预览后逐行检查单元格末尾：若某行仅溢出 1～6 个字折到第二行，微调 2～4 字措辞将其压回单行；若第 1 列含较长等宽标签（如 `\texttt{<search>/<python>}`），须将第 1 列适度放宽至 `3.4–3.9cm`（总宽不变，相应缩窄第 2 列并配合 `\resizebox{1\textwidth}{!}`），防止等宽字体溢入第 2 列。

### 跨引擎标准数学宏兼容性自检
- 避免使用依赖特定字体或宏包的生僻关系/否定宏（例如 `\npreceq` 在部分高校模板数学字体与 `tectonic` 环境下会触发 `Undefined control sequence` 报错），一律改用标准可移植 LaTeX 写法（如 `\not\preceq`），并在本地 `tectonic` 与 Overleaf（TeX Live 2022）双端验证 0 报错。

### 水平全幅对比图 + `wraptable` 环绕任务对照表版式（反窄 `minipage` 挤压）
- **常见反面坑**：在 `X.1` 中将两栏范式对比图与跨任务对比表用左右并排 `minipage` 塞在同一行，结果图被压成竖长条字小如蚁、右侧表格列宽爆窄换行凌乱，整体视觉极差；
- **标准出版级方案**：
  1. 将关键问题对比图重绘为**全幅水平双栏横幅（`~2.2–2.5:1`，`width=1\linewidth`）**独立置顶，并**删去 `(a)`/`(b)` 标题及图内小标题的括号附注**，使视觉一眼通透；
  2. 紧接其后采用 `\begin{wraptable}{r}{0.56\linewidth}`（或 `0.58\linewidth`）将跨任务对比表嵌于正文段落右侧自然环绕（表题收敛为单行，`vspace{-10pt}` 精准对齐行顶）；
  3. **任务对比表两项文案红线**：① **严禁出现“第 X 章任务 vs 第 Y 章任务”**，直接对比客观任务范式名称（如“工具交互长程任务 vs 运行框架超长程任务”）；② **单元格尽量去掉繁琐括号**，用逗号直述定量跨度与形态对比（如 `超长程多轮，20～100+ 步，突破窗口上限`），紧凑清爽。
### 长公式防 `Overfull \hbox` 与方程编号 `(X.Y)` 防掉行技巧
- **坑点现象**：在单栏学位论文中，含长期望下标的多行 `aligned` 目标式（如 $\mathbb{E}_{q \sim \mathcal{Q},\, \{\mathcal{S}^i\}_{i=1}^{G} \sim \pi(\cdot \mid q)}$ 配 `\qquad\qquad` 缩进）或含嵌套元组的 `argmax` 检索式，极易略微超出右版心而把方程编号 `(X.Y)` 挤落到下一行单独占位；
- **标准解法**：
  1. 在 `argmax` 下标中引入简洁辅助记号（如令 $k' = (q', \hat{\mathcal{S}}_{<t'}')$，下方仅写 $(k', \hat{s}') \in \mathcal{B}_{\mathrm{step}}$，正文中顺带交代 $k'$ 含义）；
  2. 多行 `aligned` 公式中压缩外层期望下标（如 $\mathbb{E}_{q \sim \mathcal{Q},\, \{\mathcal{S}^i\} \sim \pi}$），第二行改用紧凑缩进 `&\quad`，并将正则项 `- \beta \mathbb{D}_{\mathrm{KL}}(\pi_\theta \| \pi_{\mathrm{ref}})` 平衡落位，确保编号 `(X.Y)` 稳妥居中齐平在右边界且本地 `tectonic` / Overleaf 均达成 **0 `Overfull \hbox`**。

---

## 二、中文 `algorithm2e` 伪代码配置与浮动体防阻塞规范

### 1. 导言区中文 `algorithm2e` 配置（兼容 TeX Live 2022 及主流中文模板）
```latex
\usepackage[ruled,linesnumbered]{algorithm2e}
\SetAlgorithmName{算法}{算法}{算法目录}
\SetKwInput{KwIn}{输入}
\SetKwInput{KwOut}{输出}
\SetKwFor{ForEach}{对每个}{执行}{结束}
```
在方法章中使用 `\begin{algorithm}[t!] \small ... \end{algorithm}`，可避免算法块单独占满一整页空白浮动页，使其紧贴页顶与正文自然衔接。

### 2. 浮动体防队列阻塞铁律（极高频排版大坑！）
- **坑点现象**：`X.1` 关键问题图若为近似正方形（纵横比 $\approx 1:1$），设 `width=0.92\linewidth` + `[t]` 后高度会超过 LaTeX 默认 `\topfraction=0.70`，导致该图无法落页并**卡死整章的浮动体队列**——连带把后面的方法总图和算法伪代码全部挤到章末 `X.4 本章小结` 之后！
- **标准解法**：
  1. 近似方形图控制在 `width=0.75\linewidth`～`0.80\linewidth`，宽幅横图（如 `20×8 in` 方法总图）用 `width=1\linewidth`；
  2. 单栏博士论文模板一律使用 `\begin{figure}`（切勿照搬双栏顶会论文的 `figure*`，否则易触发多余换页与浮动队列延迟）；
  3. 每次编译后必须抽页渲染整章拼图，亲眼确认“图 `X-1` 在 `X.1`、图 `X-2` 在 `X.2.2`、算法在 `X.2.5`”。

---

## 三、标题层级与正文字重纪律

- **正文小标题统一用 `\subsubsection{...}`**：在高校学位论文模板（通常默认 `tocdepth=2`，目录只列至 `X.Y.Z` 三级）中，`\subsubsection` 既能在正文呈现规范清晰的四级段落小标题，又不会污染目录纯三级结构；
- **严禁 `\textbf{...。}` 伪小标题与零散加粗**：在 `X.2` 正文与列表项中克制使用 `\textbf`，保持整体版面灰度均匀、典雅庄重；
- **小节导语饱满度底线**：每个 `\subsection` 开篇导语至少保持 **1.5～2 行**（约 50～60 中文字），既不显得单薄突兀，又杜绝超过 3 行的冗余废话与 1～7 字短尾孤行。

---

## 四、原生 PPTX 汉化缩放保真、去残影与无损矢量 PDF 裁边流水线

1. **清理 `<mc:AlternateContent>` 英文/OMML 位图残影**：
   - 许多英文顶会 `.pptx` 中的 `At t_1`、`q` 等标注由 PowerPoint 公式编辑器生成，底层 XML 同时封装了 `<mc:Choice>`（OMML 公式）与 `<mc:Fallback>`（静态位图残影）。若仅修改文本不解包，导出 PDF 或在 macOS 预览时仍会冒出旧英文或缩放糊边；
   - 正确做法：解包对应的 `<mc:AlternateContent>` 块，替换为纯矢量 `<p:sp>` 文本框，用 `Songti SC`（中文）+ `Times New Roman`（斜体变量与 `baseline="-25000"` 原生下标）重写，并按 ECMA-376 `<a:rPr>` 规范顺序（`solidFill → latin → ea → cs`）排序，交付前跑 `method_pptx_toolkit.py audit` 确认 0 错。
2. **大画布原图缩放汉化三项 OOXML 避坑（极高频视觉翻车点！）**：
   - **保留原主题分层色彩（防彩字变纯黑）**：许多原论文图使用 `<a:schemeClr val="accent1"><a:lumMod val="40000"/><a:lumOff val="60000"/></a:schemeClr>` 等主题色而非直接 RGB；若用 `python-pptx` 仅检测 `color.type == 1 (RGB)`，会丢失浅蓝/浅橙/灰字分层色彩并全部退化为生硬纯黑。应先比对源与目标 `.pptx` 的 `ppt/theme/theme1.xml`（一致时在重写 `<a:rPr>` 时深度拷贝原 `<a:solidFill>`，不一致时按主题色解析为显式 `<a:srgbClr>`）；
   - **显式缩放隐式线宽与连接符箭帽（防箭头粗笨臃肿）**：将原论文宽画布（如 `25–40 in`）等比缩放到学位论文 `10.83 in` 版面（缩放比 `~0.41`）时，两类对象不会随坐标自动变细：① 缺少 `w` 属性的 `<a:ln>` 会继续按主题默认 `~1.25–1.5 pt` 渲染导致虚线框过粗；② 带 `w="lg" len="lg"` 的 `<a:tailEnd>`/`<a:headEnd>` 三角箭帽会显得巨大发胖。修复配方：对显式 `w` 按 `max(4500, round(w * scale))` 缩放、对无 `w` 的非空 `<a:ln>` 补写 `round(15875 * scale)`，并将缩放后连接符的 `w="lg" len="lg"` 箭帽统一下调为 `w="sm" len="sm"`；
   - **中文图例中轴重排与跨图术语锁死**：英文长图例（如 `Off-policy-conditioned Reasoning Traces`）译成中文后变短近一半，若不重算坐标会在图例框内留下大块尴尬白边；应按图形中轴对称重排全部图例图标与文本框，并与同章方法总图（图 `X-2`）100% 锁定统一中文术语。
3. **原生 PowerPoint 导出 + Ghostscript 无损矢量裁边**：
   - 先通过 PowerPoint（或 Keynote）另存为原生 PDF（严禁截低分位图）；
   - 再用 Ghostscript 精确测量目标页矢量边界框并无损裁边（保留 `6pt` 安全白边）：
     ```bash
     # 1. 读取第 1 页精确矢量边界框 (llx lly urx ury)
     gs -q -dNOPAUSE -dBATCH -dFirstPage=1 -dLastPage=1 -sDEVICE=bbox raw.pdf

     # 2. 按测量结果无损裁剪为纯矢量单页 PDF（示例参数）
     gs -q -dNOPAUSE -dBATCH -sDEVICE=pdfwrite -sOutputFile=cropped.pdf \
       -dFirstPage=1 -dLastPage=1 \
       -dDEVICEWIDTHPOINTS=<W> -dDEVICEHEIGHTPOINTS=<H> -dFIXEDMEDIA \
       -c "<</PageOffset [-<llx_margin> -<lly_margin>]>> setpagedevice" \
       -f raw.pdf
     ```
   - 最后将裁好的矢量 PDF 渲染为 180 DPI PNG 逐像素目视验收（检查气泡折行、图例贴边、标号防压盖），验收无瑕后再嵌入 LaTeX 并同步至 Overleaf。

---

## 五、水平并排双子图与多章增量无损 PPTX 合并规范

### 1. 双子图优先水平左右并排（`~2:1` 横幅）
- 当 `X.1` 关键问题图由 `(a)` 领域场景图与 `(b)` 先导实证/机理图共同构成时，**优先左右水平并排**（总宽高比约 `2.0:1`，两张子图外框顶底齐平、子图题 `(a)`/`(b)` 处于同一水平基线）；
- **收益**：在 LaTeX 中可直接以 `width=1\linewidth` 紧贴 `X.1` 正文排布，无需为避开 `\topfraction` 而缩窄到 `0.68–0.72\linewidth`，字号更大且节省整页空间；
- **缩放后气泡复核**：将原论文竖图统一缩放（如 `0.80×`）移入左半栏后，必须逐一肉眼检查所有短词气泡（如 3 个汉字的实体标签），防止缩放后被挤成两行，必要时定向加宽文本框 `0.15–0.20 in`。

### 2. 多章共用 `关键问题.pptx` / `mid_results.pptx` 的无损增量合并
向已含前序章节（如第 3 章）的共享 `.pptx` 中追加新章幻灯片时，严禁覆写破坏已有页面：
1. 修改前强制备份原 `关键问题.pptx` 与 `mid_results.pptx`；
2. 单独构建新章的合并页与独立 `(a)`/`(b)` 子图页（图内图表与标注尽量以原生可编辑 OOXML 矢量形状绘制，便于日后在 PowerPoint/Keynote 中直接微调）；
3. 使用 `method_pptx_toolkit.py extract-slide` 与 `merge` 无损拼接全部页面，并运行 `audit` 核验 **0 CRC/媒体/rPr 错误** 及**前序章节幻灯片 SHA-256 哈希与备份 100% 一致**；
4. 仅导出目标页号（如 `-dFirstPage=2 -dLastPage=2`）裁剪为 `figs/chX_fig1_problem.pdf`。

---

## 六、PDF 文本层全量短尾孤行（`<4 字`）与算法伪代码折行清零流水线

肉眼查看低分辨率整页拼图时，往往容易遗漏段落末行仅剩 1～4 个字的短尾行（如 `定义如下。`、`形式如下：`、`织输入。`、`度[x]：`）以及 `algorithm2e` 伪代码步骤末尾仅折出 1～3 字的孤行（如单字 `数;`）。标准清零流程如下：

1. **全页抓取真实视觉行**：在 Overleaf 编译完成后，依次滚动渲染目标章节全部 PDF 页面（`.page[data-page-number="N"]`），提取每页渲染后的 `innerText` 并按视觉行切分；
2. **自动标出所有寡尾行（含句末短尾与页首冒号寡行）**：统计每行可见中文与字母数字字符数，筛选出**非页码、非纯居中公式块且末行有效字数 $\le 5$（重点清零 $< 4$ 字）** 的全部正文段落与算法步骤；正则匹配须同时涵盖句号、分号与冒号（`[。；：]$`），专门捕获**下一页页首冒号寡行**（如 3 字 `续性：` 单独掉到页顶）以及 `algorithm2e` 伪代码行末仅折出 2～3 字的微折行；
3. **不损语义精简 4～8 字收紧一行**：
   - 正文段：精简重复定语（如 `随后，将学生模型上一轮自主生成的历史演化摘要` → `随后，将学生上一轮自生成的历史摘要`）；
   - 算法伪代码：精炼冗余动词或重复式号前缀（如 `按式 (4.8) 与式 (4.9) 计算` → `按式 (4.8)、(4.9) 计算`，`记录拆分数 $N_\rho \leftarrow j$ 与响应掩码…` → `记录 $N_\rho \leftarrow j$、掩码…`）；
4. **二次编译复查与 Overleaf 重连协同纠错**：
   - 每次修改（包括 Overleaf 会话断开重新登录后）必须严格先拉取比对 Overleaf 实时编辑器源码（Pull-Before-Push），100% 保留作者在线手动润色并合入本地后再上传，同步排查高频中文同音错字（`任然→仍然`、`显示→显式`）、叠字笔误（`如如图→如图`）及删改残留虚词（如 `且与`）；
   - 若连续高频触发 Overleaf `Recompile` 遇到 `"This project was compiled very recently, so this compile has been skipped"`，冷却 3 秒后再点一次即可恢复编译；
   - 重新编译后再次扫描全章 PDF 文本层，确认 **`X.1`/`X.2` 正文及算法伪代码内 `<4 字` 孤尾行与页首冒号寡行数量均为 `0`** 且公式编号无掉行，并将最新 Overleaf 源码回写同步至本地仓库。
