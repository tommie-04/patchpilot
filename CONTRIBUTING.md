# 参与 PatchPilot · Contributing

欢迎中英文 Issue 和 PR，包括漏掉的贡献机会、误判、安装问题、文档与流程改进。请用公开链接或虚构最小例子，去掉个人资料、凭据、私有仓库名和完整对话。实测时不要向上游发测试评论或 PR。

## 提交贡献

1. 查找已有讨论，说明使用的 Skill 版本、输入、实际结果和预期结果。
2. 对脚本先补能复现问题的测试；修改提示时保留原始输出，在相同输入下重试并记录差异。一个 PR 聚焦一个问题。
3. 核对实际行为、测试和中英文文档；运行以下检查。如实说明结果、未覆盖的情况及 AI 参与范围。贡献者需理解并核实自己的改动。

```sh
python3 -B -m unittest discover -s evals
python3 -B evals/check_candidate.py
```

请保持友善，遵守 [社区行为准则](CODE_OF_CONDUCT.md)。PatchPilot 原创内容采用 [MIT](LICENSE)，历史评测中引用的上游代码保留[原许可和版权](THIRD_PARTY_NOTICES.md)。只提交你有权贡献的内容。

## 安装与升级

按 [README](README.md) 的方式安装。使用 npx 的用户可按原安装方式更新：

```sh
npx skills update patchpilot -g
```

如从 Git 克隆并使用 `install.sh`，先 `git pull --ff-only`，比较已安装目录，将旧版本备份至 skills 目录之外，再运行 `sh install.sh codex` 或 `sh install.sh claude`。重新打开会话验证。安装器会保留不同的旧版本；回退时移走新目录并恢复备份。

## 维护者发布检查

- 在临时目录验证干净安装、重复安装、已有用户修改保护及真实只读发现。记录候选 commit、失败案例和未验证项；保留冻结评测，区分修复、兼容功能与破坏性变化。
- 仓库已公开。只发布完成审核的内容；未经许可的原始评测数据、外部代码、凭证、私人对话及未公开评测结果不得提交或打包。历史评测来源与许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
- 安装目录为 `skills/patchpilot/`，运行时脚本仅依赖 Python 标准库，在线采样可使用用户自己的 GitHub CLI，或通过访问 GitHub 的其他只读途径。

## English

Issues and PRs in English or Chinese are welcome. Describe the skill revision, input, actual and expected behavior, and a public link or synthetic example. Avoid duplicates and upstream test posts. Keep changes focused; run the two offline checks above and state actual results, limitations and whether AI was used. Review and understand your contribution. Respect the code of conduct and third-party rights.
