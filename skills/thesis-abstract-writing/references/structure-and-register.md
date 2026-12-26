# 中英文摘要六段式结构、书面语体规范与低 AI 味审计手册

撰写高水平计算机硕博学位论文摘要，核心在于**用极高的信息密度和克制流畅的书面语，让盲审专家在 2～3 分钟内看清全篇的统一研究主线、每章解决的关键问题与核心方法机理，以及经过系统验证的整体贡献**。

---

## 一、六段式自然行文结构与精确字数预算

高水平博士学位论文摘要应摒弃提纲式的 `（1）面向……的方法。` 分条体和机械的 `综上所述` 结尾，改用连贯大气的**六段式自然行文**（以 4 项递进工作的博士论文为例；2～3 项工作的硕士论文可对应缩减为 4～5 段）：

| 段落 | 功能定位 | 中文预算（字） | 英文预算（词） | 写作要点 |
|---|---|---|---|---|
| **第 1 段（总起）** | 宏观背景 → 正交任务谱系 → 范式适配原则 → 本文工作范围 | `400–450` | `200–225` | 用统一的正交维度界定全篇任务谱系；明确指出不同任务因监督信号、反馈机制与结构特征存在本质差异而分别适配不同方法，避免“线性替代”误读 |
| **第 2 段（工作 1）** | `首先，针对 [第1类任务] 中面临的 [X.1 关键问题]……` | `265–305` | `135–155` | 严格四拍：问题前置 + 提出方法 → 无主语机理一 → 无主语机理二 → 一句任务本位实验验证 |
| **第 3 段（工作 2）** | `其次，针对 [第2类任务] 中面临的 [X.1 关键问题]……` | `265–305` | `135–155` | 同上；紧扣正文 `X.1` 的核心痛点与 `X.2` 最终保留模块 |
| **第 4 段（工作 3）** | `随后，针对 [第3类任务] 中面临的 [X.1 关键问题]……` | `265–305` | `135–155` | 同上；如正文已剥离早期辅助实验或模块，摘要中必须彻底清零 |
| **第 5 段（工作 4）** | `最后，针对 [第4类任务] 中面临的 [X.1 关键问题]……` | `265–305` | `135–155` | 同上；若正文实证了跨章方法组合优势，可用半句克制带过 |
| **第 6 段（收束）** | `总体而言，本文面向……任务构建了……方法体系……` | `125–140` | `75–90` | 严格三拍语序：**任务方法体系 → 核心挑战 → 实验验证与理论参考** |
| **合计与版面目标** | 含中文 3–5 个关键词 / 英文对应 `Keywords` | **`1,630–1,700` 字（严卡 2 满页 `i–ii`）** | **`850–890` 词（整洁 3 页 `iii–v`）** | 次页中文饱满度 `85%–95%`，彻底杜绝第 3 页溢出 2～5 行挤出空白偶数页 |

---

## 二、工作段四拍架构与正反改写诊所（通用脱敏示例）

### 1. 标准四拍骨架（工作 1–4 统一节奏）

> **中文标准模板**：
> `[首先/其次/随后/最后]，针对 [第 k 类任务] 中面临的 [正文 X.1 核心关键问题一] 与 [核心关键问题二] 的问题，本文提出 <方法简称>（\textbf{X}xx \textbf{Y}yy \textbf{Z}zz，[中文方法名]）。具体来说，针对 [痛点一]，[设计/构建/提出] [模块一及直白机理]；针对 [痛点二]，[提出/设计/构建] [模块二及直白机理]。在 [该类任务，而非孤立数据集名] 上的大量实验验证了 <方法简称> 在 [核心能力维度一] 与 [核心能力维度二] 上的[优势/有效性]。`

> **英文镜像模板**：
> `[First/Second/Third/Finally], to address [Key Problem 1] and [Key Problem 2] in [Task Type k], we propose <MethodAcronym> (\textbf{X}xx \textbf{Y}yy \textbf{Z}zz). Specifically, to address [Pain Point 1], <MethodAcronym> [designs/constructs/introduces] [Module 1 and clear mechanism]; for [Pain Point 2], it [introduces/formulates] [Module 2 and clear mechanism]. Extensive experiments on [Task Type k] demonstrate the effectiveness of <MethodAcronym> in [Key Capability 1] and [Key Capability 2].`

### 2. 四类高频病症正反对比诊所

| 高频病症 | 反面示例（问题明显 ❌） | 正面改写（高水平博士摘要 ✅） |
|---|---|---|
| **模块堆砌、主语冗赘且缺少 `X.1` 问题锚点** | `首先，面向时序事件预测任务，本文提出 <方法A>。本文设计了跨步预测目标，该方法又提出了门控记忆适配器，从而实现了状态演化建模。` | `首先，针对长程时序预测任务中面临的动态分布变化与历史依赖衰减的问题，本文提出 <方法A>（...）方法。具体来说，针对常规静态微调难以刻画跨窗口状态演化的局限，构建跨窗口状态演化微调目标，引导模型沿时间维度学习行为状态的动态变化；针对直接拼接全量历史引发计算开销激增的问题，设计门控隐状态递推压缩模块，在隐空间逐窗口整合历史信息，实现长期依赖的高效保持。` |
| **口语化过渡词破坏正式节奏** | `具体来说，为克服静态微调的局限，设计……；为缓解长度膨胀，提出……；为突破探索瓶颈，引入……` | `具体来说，针对常规静态微调的局限，设计……；针对上下文长度膨胀问题，提出……；针对稀疏奖励下探索不足的问题，引入……`（**全程坚持规范统一的 `针对……`**，去掉口语化的 `为克服/为缓解/为突破/为应对`） |
| **实验写成“数据集报菜名”与指标流水账** | `在 Data-A、Data-B、Data-C 及 Public-D 共四个数据集上超越了 12 种基线（包括 Baseline-1、Baseline-2），F1 提升 3.42%，AUROC 达 0.918，在 7B 和 14B 模型上消融验证了各模块有效。` | `在真实与公开长程时序任务上的大量实验验证了 <方法A> 在跨窗口动态建模与长期依赖保持上的有效性，并在跨场景泛化与在线持续更新中保持稳健优势。`（**任务本位、克制凝练**：不列数据集名、基线数量、具体方法名与小数） |
| **收束段语序颠倒或浮夸自夸** | `综上所述，本文在多个基准上全面刷新了当前最优性能，先后应对了四类难题，提出了一系列创新算法，具有里程碑意义。` | `总体而言，本文围绕复杂时序与多步决策任务构建了机理互补的模型优化方法体系，系统应对了动态演化滞后、结构信息衰减、交互反馈稀疏与轨迹组织碎片化四重挑战；跨公开基准与真实应用场景的系统评测证实了所提方法的有效性与适用性，为同类复杂系统的模型训练与工程落地提供了系统参考。`（**严格三拍**：`任务方法体系 → 核心挑战 → 实验验证与理论参考`） |

---

## 三、中英文低 AI 味书面语体避坑词典

### 1. 中文禁词与替换清单

| 典型 AI / 公众号腔 ❌ | 推荐博士书面表达 ✅ |
|---|---|
| 解释性破折号 `——` / `—` | 改为逗号、冒号、分号或重整句式（仅保留“推理—动作—观测”类标准复合词连字符） |
| `综上所述`、`总而言之` | `总体而言` |
| `全面刷新`、`拿下`、`登顶`、`有力证实` | `验证了……的有效性与优势`、`展现出显著优势`、`保持稳健表现` |
| `呈……态势`、`赋能`、`抓手` | `表现为……`、`支撑`、`核心机制` |
| `为克服 / 为缓解 / 为突破 / 为应对`（在 `具体来说` 内混用） | 统一使用严谨规范的 `针对……` |
| `在 XX 数据集上`（摘要工作段实验句） | `在 [某类长程任务] 上的大量实验验证了……` |
| `本文设计了……；该方法提出了……`（`具体来说` 内部重复主语） | 省略内部主语，直写 `设计……；提出……` |

### 2. 英文典型 LLM 高频套话替换清单

| 典型 LLM 英文套话 ❌ | 自然克制的学术英文表达 ✅ |
|---|---|
| `---` / `—` (em-dash) | 用逗号、分号、括号或拆分短句重构 |
| `delve into`, `pivotal`, `unleash`, `unlock`, `paramount` | `investigate`, `central`, `enable`, `critical` |
| `landscape`, `tapestry`, `synergistic`, `holistic` | `spectrum`, `complementary`, `unified` |
| `a principled choice`, `a nuanced understanding` | `well-suited`, `fine-grained characterization` |
| `achieve substantial / remarkable / dramatic gains` | `demonstrate strong effectiveness`, `consistently outperform baselines` |
| `vulnerable to` / `plagued by` / `suffer severely from` | `susceptible to`, `constrained by`, `degrade under` |
| `In summary, this thesis...`（单薄结尾） | `Overall, this dissertation establishes a complementary policy optimization framework across long-horizon tasks, systematically addressing...` |

---

## 四、跨章内部防查重与红线自动化自检脚本

撰写完中英文摘要后，可运行以下轻量 Python 片段同时核查：**中文字数/英文词数预算、禁词与破折号清零、以及与第 1 章 `1.3` / 终章 `X.1` 的连续汉字重叠（防内部查重）**：

```python
import re
from pathlib import Path

def strip_tex(text: str) -> str:
    text = re.sub(r"%.*", "", text)
    text = re.sub(r"\\textbf\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^}]*\})?", "", text)
    return re.sub(r"\s+", "", text)

zh = Path("frontmatter/abstract-zh.tex").read_text(encoding="utf-8")
en = Path("frontmatter/abstract-en.tex").read_text(encoding="utf-8")

# 1. 字数与词数预算统计
zh_cjk = re.findall(r"[\u4e00-\u9fff]", strip_tex(zh))
en_words = re.findall(r"[A-Za-z0-9'-]+", re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?", " ", en))
print(f"ZH CJK chars: {len(zh_cjk)} (target 1630-1700)")
print(f"EN words: {len(en_words)} (target 850-890)")

# 2. 破折号与禁词审计
zh_banned = ["——", "综上所述", "全面刷新", "拿下", "登顶", "有力证实", "呈", "赋能", "抓手", "本文设计", "该方法提出"]
en_banned = ["---", "—", "delve", "pivotal", "unleash", "landscape", "synergistic", "principled choice", "substantial gains"]
print("ZH banned hits:", [w for w in zh_banned if w in zh])
print("EN banned hits:", [w for w in en_banned if w.lower() in en.lower()])

# 3. 与第 1 章 1.3 / 终章 X.1 的 >=15 字连续重叠审计（防内部查重）
zh_clean = "".join(zh_cjk)
for body_path in ["chapters/01-introduction.tex", "chapters/07-conclusion.tex"]:
    if not Path(body_path).exists():
        continue
    body_cjk = "".join(re.findall(r"[\u4e00-\u9fff]", strip_tex(Path(body_path).read_text(encoding="utf-8"))))
    overlaps = set()
    for i in range(len(zh_clean) - 14):
        gram = zh_clean[i : i + 15]
        if gram in body_cjk:
            overlaps.add(gram)
    print(f"Overlap >=15 CJK chars with {body_path}: {len(overlaps)}")
```
