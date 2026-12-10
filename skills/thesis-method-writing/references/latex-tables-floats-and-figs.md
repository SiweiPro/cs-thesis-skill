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
4. 渲染预览后逐行检查单元格末尾：若某行仅溢出 1～6 个字折到第二行，微调 2～4 字措辞将其压回单行，视觉紧致度立竿见影。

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

## 四、原生 PPTX 汉化去残影与无损矢量 PDF 裁边流水线

1. **清理 `<mc:AlternateContent>` 英文位图残影**：
   - 许多英文顶会 `.pptx` 中的 `At t_1`、`At t_i` 等标注由 PowerPoint 公式编辑器生成，底层 XML 同时封装了 `<mc:Choice>`（OMML 公式）与 `<mc:Fallback>`（静态英文 PNG 残影）。若仅修改文本不解包，导出 PDF 或在 macOS 预览时仍会冒出旧英文 `At t_1`；
   - 正确做法：解包对应的 `<mc:AlternateContent>` 块，替换为纯矢量 `<p:sp>` 文本框，用 `Songti SC`（中文）+ `Times New Roman`（斜体变量与 `baseline="-25000"` 原生下标）重写，并按 ECMA-376 `<a:rPr>` 规范顺序（`latin → ea → cs`）排序，交付前跑 `method_pptx_toolkit.py audit` 确认 0 错。
2. **原生 PowerPoint 导出 + Ghostscript 无损矢量裁边**：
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
