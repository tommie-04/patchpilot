# 🧭 PatchPilot

> 帮你从 GitHub 找到**真正适合动手**的开源任务，并陪你完成复现、改码、提 PR 到回复 Review 的全流程 Agent Skill。

[English](README.en.md) · [SKILL 入口](skills/patchpilot/SKILL.md) · [安装脚本](install.sh)

---

## ✨ 它能帮你做什么？

想参与开源但不知道从哪下手？只需告诉 PatchPilot 你的技术栈或兴趣，它会替你完成这些事：

- 🔍 **精准淘金**：从 GitHub 筛选 **5 个活跃、真实、未被抢占** 的可做任务，附带贡献规范、参考 PR 与第一步实验建议。
- 🛡️ **严格验真**：自动排查僵尸仓库、已指派或已有外部 PR 认领的重复任务，宁缺毋滥（证据不足会直接说明缺口）。
- 🛠️ **全程陪跑**：选定任务后，陪你**本地复现 → 读懂源码 → 参考历史 PR 改码 → 验证测试 → 起草 PR 与评审回复**。
- 🔒 **安全只读**：发现阶段全程只读；评论、认领或开 PR 默认先给草稿，经你确认后再执行。

---

## 💬 试试这样问

**1. 找适合自己的开源项目**
> 请用 PatchPilot 帮我找几个适合参与的开源项目。我擅长 Python、Agent 和 RAG，希望项目至少有 1,000 个 Star，最好有能在周末复现的 Bug。

**2. 零经验新手入门**
> 我没做过开源，帮我找 2 个不用 API Key、能在本地验证的小问题。

**3. 选定后直接开干**
> 选好后接着说「**带我做第 2 个**」，或者直接丢给它一个仓库 / Issue / Review 意见，它会自动进入对应步骤。

---

## ⚙️ 默认配置

所有默认值均可直接在对话中用**自然语言覆盖**（例如：`只要 2 个，至少 1,000 星，能离线复现`）：

| 配置项 | 默认规则 |
| :--- | :--- |
| 🎯 **推荐数量** | 5 个不同仓库（证据不足时少给并说明差几个） |
| ⭐ **Star 门槛** | ≥ 10（支持自定义，包括 0 星项目） |
| ⏱️ **维护活跃度** | 实质维护跨度超过 3 个自然月（覆盖 ≥ 3 个不同月份），且近 30 天有进展 |
| 🤝 **社区参与度** | 存在真实 Issue、实质讨论或评审，以及外部贡献者的已合并 PR |
| 📌 **任务可做性** | 核查正文、评论、指派和关联 PR，自动排除重复或已被接手的任务 |
| 📊 **排序优先级** | 个人能力匹配 & 动手可行性 > 可直接动手程度 > Star 数 |
| 📚 **参考案例** | 选定任务后，自动参照同仓库 3–5 个类似的已合并 PR |
| 🔐 **操作权限** | 发现阶段只读；评论、认领与提 PR 默认先出草稿，按授权执行 |

---

## 📦 下载与安装

**前置要求**：本地需安装并登录 GitHub CLI（`gh auth login`）。

### 方式一：使用 `install.sh`（推荐，支持 Codex / Claude Code）

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot

# 安装到 Codex（二选一）
sh install.sh codex

# 安装到 Claude Code
sh install.sh claude
```

### 方式二：使用 `npx skills`

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot
npx skills add ./skills/patchpilot -g
```

### 方式三：直接让你的 Agent 安装

复制下面这句话发给你的 Agent：

> 请从 `https://github.com/tommie-04/patchpilot` 克隆仓库，检查 `install.sh`，将 `skills/patchpilot` 安装到我当前的 Agent 中并确认安装成功；如果已有本地修改请保留。

**安装完成后**：新开一个会话即可使用 —— 在 Codex 中输入 **`$patchpilot`**，在 Claude Code 中输入 **`/patchpilot`**。

---

<details>
<summary>🗂️ 目录结构说明（点击展开）</summary>

核心 Skill 位于 `skills/patchpilot/`：

| 文件 / 目录 | 用途 |
| :--- | :--- |
| `SKILL.md` | Agent 入口与核心路由规则（判断从发现、复现、改码还是回复评审切入） |
| `agents/openai.yaml` | Codex 展示名称、简介及默认示例提示词配置 |
| `references/discovery.md` | 搜索、维护记录核实、难度评估与推荐展示指南 |
| `references/evidence.md` | 候选项目的证据格式规范（日期、链接、规则与第一步实验） |
| `references/triage.md` | 判断何时改代码、何时补充复现或先讨论的决策案例 |
| `references/patch.md` | 从方案设计、参考 PR 到复现、修改、测试与复核的完整指引 |
| `references/review.md` | PR 评审回复指南与话术示例 |
| `scripts/discover.py` | 通过 `gh` CLI 采样仓库、Issue 与已合并 PR，标记认领线索 |
| `scripts/shortlist.py` | 按数量、星数、日期和难度对证据进行校验、筛选、排序与去重 |

</details>
