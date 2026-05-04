# TasteOS

[English](README.md)

**TasteOS 给 AI Agent 装一个品味系统。**

它解决的问题很具体：通用 AI 或通用 Skill 经常给出正确但不合你口味的输出，你不得不反复修改语气、结构、密度和判断方式。TasteOS 会把这些重复纠正编译成可审计的风格规则，并在后续写作、文案、诊断和 Skill 输出中应用。

它不是通用记忆库。它只记一件事：**你希望 AI 怎么表达、怎么组织输出、怎么避开那些你不喜欢的 AI 味。**

## 它能做什么

- 在最终输出前应用已确认的写作和输出风格偏好。
- 识别用户反复纠正的相似风格问题。
- 在写入记忆前提出候选规则，而不是静默记忆。
- 用普通 Markdown 文件存储规则，方便查看、修改和迁移。
- 让记忆保持窄范围、可审计、可编辑、可验证。

TasteOS 不应该存储个人事实、秘密、任务历史、文件操作偏好、工具执行规则或项目流程规则。

## 工作方式

```text
用户纠正
-> 归类风格信号
-> 和待确认信号比较
-> 相似纠正重复出现后提出候选记忆
-> 用户确认后写入
-> 后续写作和 Skill 输出中应用已确认规则
```

核心原则：

```text
不要记住一切。把反复纠正编译成品味规则。
```

## 安装

在仓库根目录运行：

```powershell
.\scripts\install.ps1
```

脚本会把 `skill/taste-os` 复制到：

```text
~/.codex/skills/taste-os
```

安装后重启 Codex，让新的 Skill 列表重新加载。

## 可选全局入口规则

如果希望 TasteOS 自动参与后续任务，可以把这段加入你的全局或项目指令：

```text
When a task involves writing, copy, diagnostic text, content rewriting, naming, titles, summaries, or the wording/structure of another Skill's output, use the taste-os Skill before producing the final answer. If the user gives repeated similar style corrections, use TasteOS Learn Mode to propose a candidate memory before storing it.
```

## 使用示例

这些反馈可以触发 Learn Mode：

```text
这个太 AI 了。
不要这么模板。
还是太泛泛。
先给判断，不要先铺垫。
以后诊断类输出都按这个风格来。
```

当相似纠正重复出现后，TasteOS 会询问：

```text
I noticed you have corrected "template-like generic output" more than once.
Should I add this TasteOS rule?

Candidate rule:
Lead with a concrete judgment and the problem's essence before giving suggestions.

Scope: skill-output
Not for: code review or tool execution
```

## 记忆文件

```text
skill/taste-os/references/user-style.md
skill/taste-os/references/rejected-patterns.md
skill/taste-os/references/skill-output-preferences.md
skill/taste-os/references/feedback-log.md
skill/taste-os/references/memory-schema.md
```

公开模板默认不带任何私人记忆。示例放在 `examples/`。

## 验证

```powershell
.\scripts\validate.ps1
```

这个命令会运行 TasteOS 规则 linter 和 Python 单元测试。

## 打包

```powershell
.\scripts\package.ps1
```

生成文件：

```text
dist/taste-os.zip
```

## 许可证

MIT
