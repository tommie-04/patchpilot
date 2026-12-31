# PatchPilot

Find GitHub projects that need your skills. Pick an issue, test a fix and prepare a pull request with your coding agent.

[简体中文](README.zh-CN.md) · [Example shortlist](examples/agent-rag.zh-CN.md) · [How we evaluate it](evals/README.md)

> $patchpilot I know AI agents and RAG. Find active projects where I can contribute.

Get **3–5 recommendations** with links to real maintenance activity, open issues, contribution rules and a merged PR worth studying. PatchPilot checks discussions for existing work and suggests one experiment per project. It ignores star counts and returns fewer projects when evidence is thin.

> Walk me through option 2, one step at a time.

PatchPilot rechecks the issue, helps you reproduce the problem and explains the relevant code. Then it guides you through testing, a focused PR and reviewer feedback. Asking for recommendations never authorizes posting or claiming work.

## Install

With access to this private repository, clone it on macOS or Linux and install for Codex.

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot
sh install.sh codex
```

For Claude Code, use `sh install.sh claude` in the last step. Start a new session and invoke `$patchpilot` in Codex or `/patchpilot` in Claude Code. Already have the checkout? Just run the installer.

Discovery needs read access to GitHub through a connector, browser or authenticated GitHub CLI. The optional sampling script uses Python 3 and `gh`. The skill also works on a local diff offline.

The installer copies only the skill. To update, pull the latest changes, back up the existing patchpilot folder outside your skills directory and rerun the installer. To uninstall, move that folder out and restart.

## Repository

| Path | Contents |
| --- | --- |
| [skills/patchpilot](skills/patchpilot) | Installable skill, references and GitHub sampler |
| [examples](examples) | Worked recommendations |
| [evals](evals/README.md) | Tests, blind comparisons and ongoing field checks |

Review every change yourself and follow the upstream AI policy. The skill gives guidance and uses the tools available to your agent.
