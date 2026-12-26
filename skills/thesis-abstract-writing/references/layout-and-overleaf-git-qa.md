# 摘要版面根治（首页段距与行尾零瑕疵）与 Overleaf Git Bridge 协同验收手册

中英文摘要虽只有 5 页左右，却是双面学位论文排版中最容易出现**肉眼可见视觉瑕疵**的区域（首页段距撕裂、第 3 页溢出 2 行挤出空白偶数页、英文加粗词右边界超宽、短尾僵尸行），同时在多轮人机协同修改期间也最容易发生 Overleaf 手改被覆盖的事故。本手册提供完整的根治方案与自动化验收脚本。

---

## 一、根治摘要第 1 页“段落间距异常拉大”（`twoside` `\flushbottom` 陷阱）

### 1. 现象与底层成因
在主流中文高校学位论文 `twoside` 模板（基于 `ctexbook` / `book`）中，系统默认开启 `\flushbottom`（强制每一页底部齐平）。摘要第 1 页顶部有大字号居中章节标题（`摘 要` / `Abstract`），往往令正文可用高度比常规页略少 1–2 pt，刚好放不下第 30 行。

此时 LaTeX 会把该行推到下一页，并在 `.log` 中报告：
```text
Underfull \vbox (badness 10000) has occurred while \output is active
```
为了硬凑底端齐平，TeX 会将空出来的整行高度（约 18–20 pt）全部灌进第 1 页仅有的 2–3 个段落间距中，导致第 1 页段落之间的空白高度达到第 2 页的 **1.45× 以上**（在 PDF `.textLayer` 上可观测到相邻行纵坐标跨度 `dy` 从正常的 `2.37%` 异常拉伸至 `3.46%`），观感极为撕裂。

### 2. 零副作用根治方案：环境内局部 `\raggedbottom`
切勿修改模板全局行距或 `\parskip`，也不要通过胡乱加减字碰运气（微调几十字后稍一改动又会复发）。最干净、一劳永逸的根治方式是在摘要独立 `.tex` 文件**第 1 行**添加局部 `\raggedbottom`：

```latex
% frontmatter/abstract-zh.tex（通过 \input 载入 \begin{abstract}...\end{abstract} 内部）
\raggedbottom
近年来，大语言模型……
```

```latex
% frontmatter/abstract-en.tex（通过 \input 载入 \begin{abstract*}...\end{abstract*} 内部）
\raggedbottom
In recent years, large language models...
```

**为何安全且零副作用**：
- TeX 的 `\begin{abstract}...\end{abstract}` 与 `\begin{abstract*}...\end{abstract*}` 会自动建立局部编组（group），组内的 `\raggedbottom` **在退出摘要环境后立即失效**，正文 `\mainmatter` 的 `\flushbottom` 100% 不受影响；
- 生效后 `.log` 中摘要页的 `Underfull \vbox (badness 10000)` 立即清零，第 1 页与第 2 页的段间距实测 `dy` 严格恢复均匀一致（如均为 `2.36%–2.37%`），不再随字数增减出现弹性拉扯。

---

## 二、中英文摘要排版微调清单（0 超宽 / 0 僵尸行 / 0 多余空白页）

1. **中文摘要严格 2 满页控版**：
   - 中文摘要排满 2 整页（罗马页码 `i–ii`）最为优雅；若第 3 页仅溢出 2～6 行，在双面 `openright` 模式下还会紧接着自动插入第 `iv` 页空白页，导致英文 `Abstract` 延后至第 `v` 页。
   - 遇到轻微溢出时，优先微调第 1 段背景句或每段工作句中的冗余修饰语（共精简 40–80 字），使中文摘要严丝合缝收束在第 2 页底部的 `85%–95%` 处。
2. **英文首字母加粗 `\textbf{X}word` 引发的 `Overfull \hbox` 排雷**：
   - 博士英文摘要常在首次提出方法全称时对首字母加粗（如 `\textbf{T}ime-\textbf{A}ware \textbf{M}emory \textbf{T}uning`）。在 XeLaTeX / TeX Live 中，词内插入 `\textbf{...}` 切换字体会抑制 TeX 对该词自动连字符断行；一旦长英文词落到行尾附近，极易冲出右页边距 `20–30 pt`。
   - **修复手法**：每次编译后检查 `.log` 中全部 `Overfull \hbox` 警告；针对报警行微调该句前导短语长度（例如将 `this dissertation proposes` 精简为 `we propose`，或调整前置定语词序），将首字母加粗的长词顺移至行中或下一行首，同时检查英文段落末行是否留下类似 `ness.`、`tion.` 等单音节碎片，做到 **0 `Overfull \hbox` 与 0 孤碎片尾行**。
3. **中文 $\le 8$ 字短尾“僵尸行”清零**：
   - 逐页扫描中文摘要与关键词，凡段落末行有效字符数 $\le 8$ 且以 `。`/`；`/`：` 结尾者，通过在该段精准精简或补足 6～12 字使其自然收紧回前一行或饱满延伸至 `≥ 12` 字。

---

## 三、隔离式 Overleaf Git Bridge 协同与冲突保护机制

当需要同时同步 `.tex`、`.bib` 与多幅矢量 `.pdf`/`.png` 时，经浏览器脚本传递二进制文件容易触发载荷限制或上传控件兼容问题。最稳健的方案是启用 **Overleaf Git Bridge**，并做好两项工程防护：

### 1. 双仓库隔离与凭证安全
- 若论文工作区本身已关联 GitHub 等主仓库，**切勿直接在主仓库里添加 Overleaf 为第二个 remote 强行混推**（历史提交分叉极易引发冲突）。
- 正确做法：将 `.overleaf-sync/` 加入主仓库 `.gitignore`，在其下独立克隆 Overleaf 项目：
  ```bash
  git clone https://git@git.overleaf.com/<OVERLEAF_PROJECT_ID> .overleaf-sync
  ```
- 认证时使用 Overleaf 账号设置中生成的 **Git Authentication Token**（密码栏填入 token），并经由系统钥匙串（macOS Keychain `osxkeychain` 或 Windows Credential Manager）加密托管，**严禁将 token 明文写入脚本、`.git/config` 或任何版本控制文件**。

### 2. 血泪教训：Pull-Before-Push 远端冲突拦截器（防覆写作者网页端手改）
如果推送脚本只做 `git pull --rebase && cp local .overleaf-sync/ && git push`，当作者刚刚在 Overleaf 网页端手动润色了目标文件时，`cp` 会瞬间把刚刚 pull 下来的网页端手改**无声覆盖**！

必须采用以下**带远端变更检测与强制中止（Conflict Abort Guard）**的 `overleaf_sync.sh` 规范模板：

```bash
#!/usr/bin/env bash
# 安全双向同步：本地 LaTeX 工程 <-> 隔离目录 .overleaf-sync/ (Overleaf Git Bridge)
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
LOCAL_DIR="$ROOT_DIR/<TEX_PROJECT_DIR>"
SYNC_DIR="$ROOT_DIR/.overleaf-sync"

cmd="${1:-status}"
shift || true

case "$cmd" in
  status)
    git -C "$SYNC_DIR" pull --rebase --quiet
    echo "=== Overleaf HEAD: $(git -C "$SYNC_DIR" log -1 --oneline) ==="
    for f in $(git -C "$SYNC_DIR" ls-files); do
      if [ ! -f "$LOCAL_DIR/$f" ]; then
        echo "[ONLY IN OVERLEAF] $f"
      elif ! cmp -s "$LOCAL_DIR/$f" "$SYNC_DIR/$f"; then
        echo "[DIFF] $f"
      fi
    done
    ;;

  pull)
    git -C "$SYNC_DIR" pull --rebase --quiet
    for rel in "$@"; do
      mkdir -p "$(dirname "$LOCAL_DIR/$rel")"
      cp "$SYNC_DIR/$rel" "$LOCAL_DIR/$rel"
      echo "[PULLED] $rel"
    done
    ;;

  push)
    msg="${1:?Missing commit message}"
    shift
    [ "$#" -gt 0 ] || { echo "Usage: $0 push <msg> <relpath...>"; exit 1; }

    # 关键保护：记录 pull 前后的提交，若远端修改了任一目标文件则中止并展示 diff
    before_rev="$(git -C "$SYNC_DIR" rev-parse HEAD)"
    git -C "$SYNC_DIR" pull --rebase --quiet
    after_rev="$(git -C "$SYNC_DIR" rev-parse HEAD)"

    if [ "$before_rev" != "$after_rev" ]; then
      remote_changed="$(git -C "$SYNC_DIR" diff --name-only "$before_rev".."$after_rev")"
      conflict=0
      for rel in "$@"; do
        if printf '%s\n' "$remote_changed" | grep -Fxq "$rel"; then
          echo "[ABORT] Overleaf 远端存在未合并的新修改: $rel"
          diff -u "$LOCAL_DIR/$rel" "$SYNC_DIR/$rel" || true
          conflict=1
        fi
      done
      if [ "$conflict" -ne 0 ]; then
        echo "请先合并上述 Overleaf 手改后再重新推送（已阻止覆盖）。"
        exit 2
      fi
    fi

    for rel in "$@"; do
      mkdir -p "$(dirname "$SYNC_DIR/$rel")"
      cp "$LOCAL_DIR/$rel" "$SYNC_DIR/$rel"
      git -C "$SYNC_DIR" add -- "$rel"
    done

    if git -C "$SYNC_DIR" diff --cached --quiet; then
      echo "[NOOP] 目标文件与 Overleaf 已完全一致。"
      exit 0
    fi

    git -C "$SYNC_DIR" commit -m "$msg"
    git -C "$SYNC_DIR" push origin master
    echo "[PUSHED] $(git -C "$SYNC_DIR" log -1 --oneline)"
    ;;
esac
```

---

## 四、Overleaf 线上 `.textLayer` 段距均匀度与僵尸行双项验收脚本

推送后在 Overleaf 浏览器中点击 `Recompile` 并确认 `a[href*="output.pdf"]` 链接刷新，运行以下浏览器控制台脚本遍历摘要全部页码（例如第 `5` 至 `9` 页，按实际 PDF 物理页号调整），同时验证：
1. **段距 `dy` 均匀度**：相邻视觉行纵坐标差是否稳定（无 `>1.25×` 异常段距拉伸）；
2. **僵尸行清零**：全部中文段末行 `<= 8` 字或英文过短尾行均为 `0`。

```javascript
async (pages = [5, 6, 7, 8, 9]) => {
  const results = [];
  for (const p of pages) {
    const el = document.querySelector(`.page[data-page-number="${p}"]`);
    if (!el) continue;
    el.scrollIntoView({ block: 'center' });
    await new Promise(r => setTimeout(r, 450));
    const spans = [...el.querySelectorAll('.textLayer span')]
      .filter(s => s.textContent.trim());
    // 按 top 纵坐标（百分比或像素）聚合视觉行
    const lines = [];
    for (const s of spans) {
      const top = parseFloat(s.style.top || '0');
      let row = lines.find(l => Math.abs(l.top - top) < 0.45);
      if (!row) { row = { top, text: '' }; lines.push(row); }
      row.text += s.textContent;
    }
    lines.sort((a, b) => a.top - b.top);
    const dys = [];
    for (let i = 1; i < lines.length; i++) {
      const dy = +(lines[i].top - lines[i - 1].top).toFixed(2);
      if (dy > 1.0 && dy < 6.0) dys.push(dy);
    }
    const maxDy = dys.length ? Math.max(...dys) : 0;
    const medDy = dys.length ? dys.slice().sort((a,b)=>a-b)[Math.floor(dys.length/2)] : 0;
    const zombies = lines.filter(l => {
      const t = l.text.trim();
      const cjk = (t.match(/[\u4e00-\u9fff]/g) || []).length;
      return cjk > 0 && t.length <= 8 && /[。；：]$/.test(t);
    });
    results.push({
      page: p,
      lineCount: lines.length,
      medianDy: medDy,
      maxDy,
      gapStretched: medDy > 0 && maxDy > medDy * 1.25,
      zombies: zombies.map(z => z.text.trim()),
      lastLine: lines.length ? lines[lines.length - 1].text.trim() : ''
    });
  }
  return results;
}
```
