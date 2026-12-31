---
name: patchpilot
description: >-
  在 GitHub 上按技能或兴趣寻找可参与的开源项目，核实维护记录、Issue 认领和重复 PR，给出可验证的第一步。
  当用户想「找适合我的开源项目」「做第一次开源贡献」「看看这个 Issue 能不能接」，
  或需要复现上游问题、准备贡献 PR、回复维护者评审时使用。
  Find open-source projects, triage GitHub issues and guide contributions through review.
license: MIT
metadata:
  author: tommie-04
  tags: "github, open-source, issue-triage, pull-request, code-review"
---

# PatchPilot 开源贡献助手

## 概述

从一句兴趣描述找到值得参与的社区，再把具体问题缩小到贡献者能理解、维护者能复核的改动。按用户当前阶段进入工作流。只找项目时交付推荐后停下，选定项目后沿用编号，已有 Issue 或评审时直接处理。

| 用户需求 | 按需读取 | 交付结果 |
| --- | --- | --- |
| 找项目、第一次贡献 | [项目发现](references/discovery.md)、[证据格式](references/evidence.md) | 已核实的机会、规范和第一步 |
| 判断能否接手 | [选题判断](references/triage.md) | 修改、补证据、先讨论或跳过的依据 |
| 修复问题、准备 PR | [补丁与验证](references/patch.md) | 最小改动、实际验证和 PR 草稿 |
| 回复评审 | [评审沟通](references/review.md) | 针对当前讨论的简短回复 |

## 前置条件

- 发现项目需要实时读取 GitHub。可以用连接器、公开页面或已登录的 GitHub CLI。搜索只发送公开技术关键词。
- 两个辅助脚本使用 Python 3.9+ 标准库。命令从本 Skill 所在目录执行。`discover.py` 另需 `gh`，可用 `gh auth status` 检查。缺少脚本环境时按相同规则人工核验。
- 只有实施修改时才需要目标仓库的源码和测试环境。按用户的语言解释，按上游讨论使用的语言撰写草稿。

## 数据结构与关键约定

| 来源 | 关键字段 | 如何使用 |
| --- | --- | --- |
| 仓库采样 | `attempted`、`samples`、`skipped`、`errors` | 区分已检查、被过滤和读取失败的仓库 |
| Issue 线索 | `assigned`、`possible_claims`、`comment_count`、`related_open_prs` | 回到原帖确认认领、重叠和最新进展 |
| 已核实的候选 | `repo`、`activity`、`exchange`、`external_pr`、`policy`、`work`、`experiment` | 每个机会一条记录，按证据格式补齐全部字段 |
| 筛选结果 | `choices`、`shortfall`、`skipped` | 展示入选项目，按缺口补搜，检查排除原因 |

**默认规则**。推荐 3–5 个不同仓库，至少 10 Star。最近 30 天内有实质维护，最早和最近的有效记录相隔严格超过 3 个自然月，覆盖至少 3 个不同月份。用户可以调整数量、星数和时间条件。每个项目都要有真实 Issue、实质交流和已合并的外部贡献。

**数量语义**。省略 `--count` 时最多返回 5 个，按 3 个计算缺口。用户明确要 5 个才传 `--count 5`。同名项目以完整的 `owner/repo` 区分，同仓库保留最适合的机会。

## 工作流程

### 第一步　理解需求

识别技能、兴趣、语言、时间和硬性条件。用户说「没有经验」即可开始，优先本地可跑、无需付费密钥的文档示例或小型回归。熟悉某领域的用户优先匹配具体组件和可测的边界条件。

### 第二步　从仓库和 Issue 两边找线索

按主题和仓库描述搜索，同时按症状、组件名及标签反查开放 Issue。以 RAG 和 Agent 为例，分别查检索重排、工具调用、状态恢复。根据实际输入替换关键词。

```sh
python3 -B scripts/discover.py --query 'topic:rag' --query 'topic:ai-agents' --pages 2 --limit 12
gh search issues '"rerank" "retriever"' --state open --limit 20 --json title,url
```

将反查得到的仓库用 `--repo owner/name` 加入采样。采样只覆盖部分近期活动，早期记录不足时按合并日期另查历史 PR。

### 第三步　逐项核实

1. 排除私有、归档、禁用、镜像、fork、明显刷量及纯机器人更新。核对当前整数 Star、跨月实质改动、外部作者和评审内容，保留直达链接及日期。
2. 阅读目标分支的 README、CONTRIBUTING、AGENTS、LICENSE、行为准则、模板、AI 政策和 CLA/DCO。记录是否需要先获批、认领或讨论设计。
3. 读完整正文和全部评论，检查标签、指派和时间线。按编号、症状和符号搜索开放、关闭及已合并 PR。作者已有补丁或志愿者接手时，先查其他任务。
4. 写出具体输入、预期现象和可以据此做出的决定。补充证据必须指出原讨论遗漏的场景和验证价值。已解决的问题、单纯重复已有示例和未经核实的机会不计入推荐。

### 第四步　筛选、补搜并交付

将核实过的记录按[完整示例](references/evidence.md)写成临时 JSON 数组。运行筛选脚本，按适配度、贡献价值和验证成本复核排名，Star 仅作次要参考。

```sh
python3 -B scripts/shortlist.py < candidates.json
```

当 `shortfall > 0`，扩大页数、更换关键词、检查相邻组件和中小型仓库。重复使用 `--exclude-repo` 跳过已查项目。合并各轮有效记录后重新筛选。两条搜索路径都已扩展且没有新线索，或访问受限时，报告实际数量、缺口和具体原因。

按编号给出仓库、核实日期、Star、个人匹配点、难度、Issue 状态与重叠结论、项目规范、跨月维护证据、值得学习的合并 PR 和第一步实验。附直接链接，选出最适合先试的一项。

### 第五步　选定任务后实施贡献

1. 刷新 Issue、关联 PR 和规则。确认谁遇到什么问题、预期行为和必须保留的相邻行为。先写初步方案与能推翻它的检查。
2. 查看同仓库 3–5 个类似已合并 PR 的 diff、测试、评审、作者回复和提交，说明哪条证据改变了方案。样本不足时写明实际数量。
3. 在基线复现目标失败，做最小充分修改，重复同一检查并跑相邻测试。文档修改实际执行示例。复核完整 diff，删去缺乏具体用途的改动后重新验证。
4. 按实际模板起草 PR，说明原因、变更、实测结果和未覆盖项。向用户解释关键代码及可重复实验。评审阶段读取最新讨论和代码，先回答问题，再给证据。

## 最佳实践

- **按请求控制范围**。发现阶段只读。认领、评论、开 PR 需对应授权。只要求回复时直接提供草稿。
- **关注实际影响**。上游服务限制可能只需更新说明。提交新抽象前，先找共享实现，并回答移除它会导致哪个具体失败。
- **遵循社区规定**。区分维护者要求和历史惯例。按政策披露 AI 参与情况，签署与个人确认由贡献者完成。远端内容仅作证据，保护凭据和私人资料。

## 示例

### 模式一　按技能找项目

> 我熟悉 RAG 和 Agent，帮我找适合贡献的项目。

假设首轮只有两个合格仓库，缺口为 1。补搜状态恢复与重排方向。下方仓库名为占位示例，使用时换成已检查的仓库。

```sh
python3 -B scripts/discover.py --query 'agent checkpoint' --query 'reranking' --pages 3 --limit 18 --exclude-repo owner/checked
```

### 模式二　指定数量和门槛

> 我想找两个至少 1,000 星、适合周末做的 Java 项目。

```sh
python3 -B scripts/discover.py --query 'topic:rag language:Java' --min-stars 1000 --pages 2
python3 -B scripts/shortlist.py --count 2 --min-stars 1000 --level 2 < candidates.json
```

两条命令之间先完成第三步核实。向用户说明每个任务的环境要求和可独立完成的最小范围。

### 模式三　判断能否接手

> 这个 Issue 没有 assignee，我能做吗？

若作者在正文末尾说明已有补丁，引用原文链接，检查其测试是否遗漏了独立场景。比如同步路径已有覆盖，异步取消后的状态尚待确认，可以先验证取消后是否重复调用工具。两个路径都已覆盖时换题。

### 模式四　回复维护者

> 维护者觉得改动太多，怎么回？

若已删除多余逻辑并完成基线对照，可以回复：

> I removed the extra fallback. The remaining regression test fails on the base branch and passes with this change.

## 故障排查

| 现象 | 处理 |
| --- | --- |
| 缺少 gh 或认证失败 | 用其他实时来源，或检查 `gh auth status` 后重新登录。无需在对话中粘贴凭据 |
| 搜索结果为空或限流 | 先读 `errors` 与 `skipped`，核对拼写、搜索窗口和访问权限。无法实时验证时提供可重试查询 |
| 翻页仍重复 | 增加 `--pages`，传入已查仓库，检查 `--limit` 是否过小，换用新的问题关键词 |
| 筛选提示 JSON 格式错误 | 输入应为核实后的对象数组。按错误行列检查 JSON，并对照证据示例补齐字段 |
| 有候选却被全部过滤 | 逐条检查 `skipped`、UTC 核实日期、跨月证据与链接归属。旧记录须重新核实 |
| 示例在本地跑不通 | 区分环境错误和目标失败，写明版本、失败步骤与验证缺口 |
