# 一句话选社区 · Agent 与 RAG

> 用 PatchPilot，我比较熟悉 Agent 和 RAG，帮我在 GitHub 上找相关的可以维护、做贡献的项目或社区。

2026 年 12 月 31 日 UTC 的早期版本只读调查，用于展示怎样从 Issue 找到可验证的下一步，不是按当前 RC3 门槛筛选的实时推荐清单。当前默认五项、10 星、三个月以上实质维护及近 30 天活跃，证据不足时可少给。可参考 [RC3 实测](../evals/field/2026-12-31-rc3.md)，实际选题必须重新核对证据。先从主题和项目描述抽样 14 个仓库，再从含 reranking 的求助 Issue 反查 6 个。首批查询偏向 Python，未做全站排名。下列判断来自抽样和逐条阅读，开始前应重查。没有替用户认领任务。

## 1 · Haystack — 从检索失败定位入手

如果想先做一个不需要付费 API 的小实验，我会从这里开始。11 月的 [PDF 转换修复](https://github.com/deepset-ai/haystack/pull/13850) 和 12 月的 [BM25 边界修复](https://github.com/deepset-ai/haystack/pull/14479) 都已合并。后者由另一位贡献者提交并经过[评审](https://github.com/deepset-ai/haystack/pull/14479#pullrequestreview-6564591055)，可以参考它如何把一个边界条件收进测试。

**先验证，再讨论。** [检索诊断 RFC #11867](https://github.com/deepset-ai/haystack/issues/11867) 已有人提议做原型，也有[过滤与重排实验](https://github.com/deepset-ai/haystack/issues/11867#issuecomment-8097102320)。不要再发一份相同的实现申请。建议用三篇合成文档，让关键词与向量检索各自命中不同的文档，检查目标文档是否在合并去重时消失。记录每一步的文档 ID 和名次。如果能证明现有诊断信息不足，再给原讨论补一份最小反例。若现有工具足够，保留学习记录即可。

[贡献规则](https://github.com/deepset-ai/haystack/blob/main/CONTRIBUTING.md)要求避开内部任务、本人审查并测试，完全由 AI 生成的 PR 要说明。[AGENTS.md](https://github.com/deepset-ai/haystack/blob/main/AGENTS.md) 要求社区贡献者同时只开一个 PR，并先读拒收清单。

## 2 · Murmury — 为长文档设计本地检索

[11 月的 Word 与 PowerPoint 导入](https://github.com/GianlucaBave/murmury/pull/6)和[12 月的邮件材料支持](https://github.com/GianlucaBave/murmury/pull/252)来自不同贡献者，均由项目作者合并。参考后者理解材料如何进入应用。[作者还在逐条点评检索提案](https://github.com/GianlucaBave/murmury/issues/54#issuecomment-8210696896)。

**限时提案，尚未选人。** [#54](https://github.com/GianlucaBave/murmury/issues/54) 要求在文档超过模型上下文时才启动检索，提案截止为罗马时间 2027 年 1 月 1 日 23:59。请先确认窗口仍开放，并读[已关闭的相关尝试](https://github.com/GianlucaBave/murmury/pull/150)。先用英、意、德三种语言的合成长文档，把答案放在开头、中间和末尾。对比截断与检索后正确页进入上下文的比例，记录延迟与模型不可用时的行为。这能练习跨语言召回和页码溯源。

[参与规则](https://github.com/GianlucaBave/murmury/blob/main/CONTRIBUTING.md)涉及 CLA、工作量与进度承诺。按 Issue 先发方案、选中再开发，新增依赖须先获同意。不得保存通话内容。窗口过期后先找获选方案，不再鼓励竞争提交。

## 3 · LightRAG — 帮已有图检索补丁找遗漏

[11 月的模型调用修复](https://github.com/HKUDS/LightRAG/pull/4522)和[12 月的图边标识修复](https://github.com/HKUDS/LightRAG/pull/4603)表明项目持续合并改动。后者适合学习为什么拼接两个实体名可能丢失边界。

**配合现有 PR。** [#5654](https://github.com/HKUDS/LightRAG/issues/5654) 已有 [#5655](https://github.com/HKUDS/LightRAG/pull/5655)，[维护成员已检查持久化和共同邻居](https://github.com/HKUDS/LightRAG/issues/5654#issuecomment-8101532959)。先看现有测试是否已覆盖交换输入顺序、重复合并和多个分隔符，再选一个未覆盖组合比较合并前后的邻居与来源。只有找到新差异才值得回复。向量存储 ID 是[另一条已有 PR 的问题](https://github.com/HKUDS/LightRAG/pull/4286)，勿混入。

[贡献规范](https://github.com/HKUDS/LightRAG/blob/main/.github/CONTRIBUTING.md)要求以 main 为目标，优先扩展现有测试，通过 pre-commit 和相关测试，填完整模板。[提交说明用英文](https://github.com/HKUDS/LightRAG/blob/main/AGENTS.md)。

## 4 · AutoGPT — 研究 Agent 的模型路由

[11 月的调度幂等修复](https://github.com/Significant-Gravitas/AutoGPT/pull/16904)和[12 月的接入提示改进](https://github.com/Significant-Gravitas/AutoGPT/pull/18428)均已合并。参考后者如何把外部服务接入限制讲给用户。

**先确认设计。** [#18973](https://github.com/Significant-Gravitas/AutoGPT/issues/18973) 希望用户可以直接用自己的 xAI 账户调用 Grok。抽样时没有指派，按编号与关键词查找未确认有直接实现的活跃 PR。先对照[现有模型目录改动](https://github.com/Significant-Gravitas/AutoGPT/pull/14883)，画出聊天和工作流两条路径，用 mock 验证用户自带密钥与平台计费的分界。不要为提案接入真实账户。这个功能范围较大，应先取得范围共识。

[贡献指南](https://github.com/Significant-Gravitas/AutoGPT/blob/dev/CONTRIBUTING.md)指定 dev 分支，平台目录涉及 CLA，大改动优先讨论并使用 Draft PR。[Agent 规范](https://github.com/Significant-Gravitas/AutoGPT/blob/dev/AGENTS.md)要求模型署名、PR 披露、带 scope 的标题和相关验证。核心成员的内部工单流程不应直接套到外部贡献者身上。

选一个编号就可以继续。若选 1，下一步只做一件事：检查 RFC 最新进展，并确认三篇文档的实验能否提供新信息。
