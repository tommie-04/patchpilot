# 🧭 PatchPilot

[![Offline checks](https://github.com/tommie-04/patchpilot/actions/workflows/checks.yml/badge.svg)](https://github.com/tommie-04/patchpilot/actions/workflows/checks.yml)

> 帮你从 GitHub 找到真正适合动手的开源任务，并陪你完成复现、改码、提 PR 到回复 Review 的全流程 Agent Skill。

[English](README.en.md) · [SKILL 入口](skills/patchpilot/SKILL.md) · [MIT](LICENSE)

---

## ✨ PatchPilot 是什么？

想找一个自己能修完、能验证、能提 PR 的问题？告诉 PatchPilot 你会什么，或说「这是我第一次做开源」。

> **普通搜索**　20 条 `good first issue` 都没有 assignee，看起来随便挑。<br>
> **PatchPilot**　作者写了 “I have a patch ready”，评论里有人说「我来修」，或已有同范围 PR？先换题。<br>
> **再看社区**　排除机器人和作者自行合并的 PR，找外部贡献者与维护者真正协作的记录。

- **优先独立修复**。默认推荐 3–5 个仓库，争取找到至少 3 个可独立提交的机会。补充验证和提案单列，找不够会说明原因。
- **按项目规矩动手**。先查贡献指南、AI 政策、CLA/DCO 和安全披露要求。选题后参考同仓库 3–5 个类似合并 PR。
- **发现阶段只读**。认领、评论或提交 PR 前先给草稿，按你的授权执行。

### 你会收到这样的推荐

> **示例 · 虚构仓库与占位链接，命令未执行**
>
> **demo/retriever-kit** · ★ 846 · 示例核实日 2026-05-31
>
> **推荐独立修复** · Python / RAG · 入门 · 无需 API Key
>
> 你熟悉检索流程。这个问题只涉及重排前的空结果分支，可用本地 fixture 验证。
>
> [维护者评审 · 05-20](https://example.org/demo/retriever-kit/pull/71#discussion_r1) · [已合并 PR #71](https://example.org/demo/retriever-kit/pull/71) 可参考如何模拟重排器。
>
> **已排除 #82**　无人指派，但作者在评论中说已有补丁。
>
> **选 [#89](https://example.org/demo/retriever-kit/issues/89)**　完整讨论无人认领，按编号和函数名未发现重叠 PR。贡献指南允许直接提修复和回归测试。
>
> **第一步**　在隔离环境中运行现有用例 `python -m pytest tests/test_rerank.py -k empty_candidates`。
>
> **预期**　当前空列表触发 `IndexError`。让 `rerank([])` 返回 `[]`，复跑用例，再检查非空排序保持不变。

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

[npx skills 支持 70+ 个客户端](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)，包括 Cursor、GitHub Copilot 和 Gemini CLI。按各客户端方式调用。

**手动安装**　运行 `git clone https://github.com/tommie-04/patchpilot.git`，把仓库内整个 `skills/patchpilot` 文件夹复制到客户端的技能目录，例如 Codex 的 `~/.codex/skills/`。

两个可选脚本需要 **Python 3.9+**，采样脚本另需已登录的 `gh`。缺少依赖时，Agent 可通过 GitHub 页面或连接器逐项核验。

例如：

> 我熟悉 RAG 和 Agent，只找能自己修完提 PR 的问题。

> 我擅长 Java，帮我找 5 个至少 1,000 星、适合做功能贡献的项目。

> 我没做过开源，帮我找 2 个不用 API Key、能在本地验证的小问题。

选中一个项目后，说「带我做第 2 个」，或直接提供仓库、Issue 或 Review 链接。

> 在线发现项目需要 Agent 能读取 GitHub；可使用浏览器、GitHub 连接器或已登录的 GitHub CLI（`gh`）。安装公开 Skill 本身不需要登录 GitHub。

---

## ⚙️ 默认配置

所有默认值都可以直接在对话中用**自然语言调整**（例如：`只找 2 个，至少 1,000 星，能离线复现`）：

| 配置项 | 默认规则 |
| :--- | :--- |
| **推荐数量** | **3–5 个**不同仓库。独立机会少于 3 个时继续补搜，仍不足则说明缺口。可指定数量 |
| **Star 门槛** | **≥ 10**（支持自定义，包括 0 星） |
| **维护活跃度** | 实质维护跨度超过 **3 个自然月**（覆盖 ≥ 3 个不同月份），且近 30 天有进展 |
| **社区参与度** | 有真实 Issue、实质讨论或评审，以及外部贡献者的已合并 PR |
| **任务可做性** | 核查正文、评论、指派和关联 PR，排除重复或已有人接手的工作 |
| **排序优先级** | 难度只作上限过滤。默认先排可独立提交的任务，再按适配度排序，同分看 Star。Agent 另行复核任务价值 |
| **参考 PR** | 选定任务后，尽量参考同仓库 **3–5 个**类似的已合并 PR |
| **操作权限** | 发现阶段只读；评论、认领和开 PR 默认先出草稿，按你的授权执行 |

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

欢迎通过 Issue 分享使用体验或提交改进。PatchPilot 采用 [MIT 许可证](LICENSE)。
