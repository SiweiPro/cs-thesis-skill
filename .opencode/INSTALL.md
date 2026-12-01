# Installing CS Thesis Skill for OpenCode

## 安装步骤

1. **克隆仓库：**
   ```bash
   git clone https://github.com/SiweiPro/cs-thesis-skill.git ~/.agents/repos/cs-thesis-skill
   ```

2. **链接技能目录：**
   ```bash
   mkdir -p ~/.config/opencode/skills
   for d in ~/.agents/repos/cs-thesis-skill/skills/*/; do
     name=$(basename "$d")
     ln -sfn "$d" ~/.config/opencode/skills/"$name"
   done
   ```

3. **在对话中触发技能：**
   - “帮我梳理计算机博士论文的主线和递进逻辑” → `thesis-brainstorming`
   - “帮我定一个不超过22字的毕业论文题目并排雷” → `thesis-title`
   - “帮我设计计算机硕士/博士论文纯三级目录框架” → `thesis-outline`
   - “帮我生成可编辑的毕业论文研究内容总图” → `thesis-overview-figure`
