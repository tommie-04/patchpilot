# PatchPilot

告诉 Agent 你擅长什么，找到值得参与的 GitHub 社区，再一步步完成一次有用的贡献。

[English](README.md) · [真实推荐示例](examples/agent-rag.zh-CN.md) · [评测记录](evals/README.md)

> $patchpilot 我熟悉 Agent 和 RAG，帮我找几个适合参与维护的开源项目。

默认推荐 **3–5 个项目**。每个项目都附上维护者和贡献者的协作记录、开放的 Issue、值得参考的 PR、贡献规范和一个能亲手验证的切入点。Star 数不参与排名，证据不足时会少推荐。

> 选第 2 个，带我一步一步做。

Agent 会重新检查有没有人接手，带你复现问题、读懂相关代码、验证修改、准备 PR 和回复评审。只请求推荐时不会替你认领任务或发消息。

## 安装

在 macOS 或 Linux 上，用有权访问该私有仓库的 GitHub 账号执行以下命令。

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot
sh install.sh codex
```

Claude Code 用户将最后一行替换为 `sh install.sh claude`。已有本地仓库时只需执行安装命令。新开会话，在 Codex 输入 `$patchpilot`，在 Claude Code 输入 `/patchpilot`。

发现项目需要 GitHub 只读访问，可使用连接器、浏览器或已登录的 GitHub CLI。可选的采样脚本使用 Python 3 和 `gh`。离线也能检查本地 diff。

安装脚本只复制 Skill。升级时先拉取最新代码，把旧版 patchpilot 文件夹移到 skills 目录外备份，再重新安装。卸载时移出文件夹并重启会话。

## 目录

| 路径 | 内容 |
| --- | --- |
| [skills/patchpilot](skills/patchpilot) | Skill 本体、参考指南、GitHub 采样脚本 |
| [examples](examples) | 真实推荐案例 |
| [evals](evals/README.md) | 自动化测试、盲测对照和持续实测记录 |

提交前请亲自核对改动，遵守目标项目的 AI 使用规范。Skill 提供工作指引，工具权限由你的 Agent 环境管理。
