# 🧭 PatchPilot

> 帮你从 GitHub 找到真正适合动手的开源任务，并陪你完成复现、改码、提 PR 到回复 Review 的全流程 Agent Skill。

[English](README.en.md) · [SKILL 入口](skills/patchpilot/SKILL.md) · [贡献指南](CONTRIBUTING.md) · [MIT](LICENSE)

---

## ✨ PatchPilot 是什么？

想参与开源，但只让 Agent 一句“帮我找个项目修 Issue 提 PR”，往往容易忽略项目规范、做出不合要求或重复的改动，既帮不上维护者，自己也很难真正学到东西。

**PatchPilot** 希望帮你把这件事做扎实：

- 🔍 **看真实活跃度，不止看 Star**：默认从 GitHub 挑选 **5 个**持续维护且有真实 Issue、PR 和社区交流的项目；筛掉已被认领或重复的任务。证据不足时如实少选。
- 📜 **先懂规矩，再动手**：针对具体项目核查 `CONTRIBUTING`、贡献模板、AI Policy、CLA/DCO 与维护者讨论，并参考同仓库 **3–5 个类似已合并 PR** 再定方案。
- 🛠️ **零经验也能上手**：只需说说你擅长或感兴趣的方向（没经验也没关系），它会给出难度适配的任务（Bug、功能、文档或测试均可）和第一步本地实验建议。
- 🔒 **默认只读，边界清晰**：发现与评估阶段只读；评论、认领或开 PR 默认先给草稿，经你确认后再执行。

---

## 🚀 安装与使用

### 🤖 方式一：直接让 Agent 安装并使用（推荐）

复制下面这段口令，发送给你的 Agent：

```text
请安装这个 Skill，并按照它的流程帮我找到适合参与的开源项目：
https://github.com/tommie-04/patchpilot

我的情况：我熟悉 Python 和 AI Agent，希望找到能在本地复现的问题。
```

最后一句可以换成你的技能、兴趣或要求。没有开源经验，也可以直接说「我想第一次参与开源」。

### ⌨️ 方式二：使用 npx 安装

如果已安装 Node.js，在终端运行：

```bash
npx skills add tommie-04/patchpilot --skill patchpilot -g
```

选择你的 Agent。安装完成后新开会话，Codex 用 `$patchpilot`，Claude Code 用 `/patchpilot`，告诉 Agent 你的需求。

例如：

> 我擅长 Java，帮我找 5 个至少 1,000 星、适合做功能贡献的项目。

> 我没做过开源，帮我找 2 个不用 API Key、能在本地验证的小问题。

选中一个项目后，说「带我做第 2 个」，或直接提供仓库、Issue 或 Review 链接。

> 在线发现项目需要 Agent 能读取 GitHub；可使用浏览器、GitHub 连接器或已登录的 GitHub CLI（`gh`）。安装公开 Skill 本身不需要登录 GitHub。

---

## ⚙️ 默认配置

所有默认值都可以直接在对话中用**自然语言调整**（例如：`只找 2 个，至少 1,000 星，能离线复现`）：

| 配置项 | 默认规则 |
| :--- | :--- |
| 🎯 **推荐数量** | **5 个**不同仓库（证据不足时少给并说明差几个，不凑数） |
| ⭐ **Star 门槛** | **≥ 10**（支持自定义，包括 0 星） |
| ⏱️ **维护活跃度** | 实质维护跨度超过 **3 个自然月**（覆盖 ≥ 3 个不同月份），且近 30 天有进展 |
| 🤝 **社区参与度** | 有真实 Issue、实质讨论或评审，以及外部贡献者的已合并 PR |
| 📌 **任务可做性** | 核查正文、评论、指派和关联 PR，排除重复或已有人接手的工作 |
| 📊 **排序优先级** | 先看能力适配、任务价值和验证难度，再优先可直接着手的机会；Star 作为次要参考 |
| 📚 **参考 PR** | 选定任务后，尽量参考同仓库 **3–5 个**类似的已合并 PR |
| 🔐 **操作权限** | 发现阶段只读；评论、认领和开 PR 默认先出草稿，按你的授权执行 |

---

<details>
<summary>🗂️ Skill 目录结构（点击展开）</summary>

核心文件位于 `skills/patchpilot/`：

| 文件 / 目录 | 用途 |
| :--- | :--- |
| `SKILL.md` | Agent 入口，根据请求决定从发现、复现、改码还是回复评审切入 |
| `agents/openai.yaml` | Codex 展示名称、简短介绍和默认示例提示 |
| `references/discovery.md` | 搜索、维护记录核实、难度判断与推荐展示指南 |
| `references/evidence.md` | 候选项目的证据格式规范（日期、链接、规范与第一步实验） |
| `references/triage.md` | 判断何时改代码、何时补充复现或先讨论的决策案例 |
| `references/patch.md` | 从初步方案、参考 PR 到复现、修改、测试与复核的指引 |
| `references/review.md` | 评审回复示例，帮助判断该改代码、补证据还是澄清需求 |
| `scripts/discover.py` | 通过 `gh` CLI 采样仓库、Issue 和已合并 PR，标出可能已认领的线索 |
| `scripts/shortlist.py` | 对整理好的证据按数量、星数、日期和难度进行校验、筛选、排序与去重 |

</details>

欢迎通过 Issue 分享使用体验或提交改进。PatchPilot 原创内容采用 [MIT 许可证](LICENSE)，历史评测引用的上游代码保留[原许可证及归属声明](THIRD_PARTY_NOTICES.md)。
