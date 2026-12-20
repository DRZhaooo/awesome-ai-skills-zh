# 技能管理 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 7 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[技能管理](#cat-skills)

<a id="cat-skills"></a>

## 技能管理

[按任务查找技能](#find-skills) · [编写和改进技能](#skill-creator) · [用反例测试技能说明](#writing-skills) · [复盘 AI 工作过程](#diagnosing-superpowers) · [评估本地技能](#evaluate-skill) · [根据评估改进技能](#improve-skill) · [设计技能评估标准](#metric-pack-designer)

<a id="find-skills"></a>

### 按任务查找技能

`find-skills`　从具体需求出发搜索可用的技能，对比来源和用途，列出候选仓库与安装方法。

**使用前请核对工具与权限**

**示例请求**

> 我想批量整理访谈记录，生成带发言人和待办的纪要。请找最多三个相关技能，列出来源、使用条件和差异，暂时不要安装。

- **适用环境**　Agent Skills
- **准备**　需要联网。使用命令行搜索时还需 Node.js 和 npx。
- **用法**　先阅读 Vercel 的技能目录和命令行工具说明。让助手只列出候选项，核对每个技能的作者、脚本和权限后再决定是否安装。
- **检查结果**　安装量只能作为参考。安装前核对仓库、权限和附带脚本。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Vercel
- **来源**　[Vercel · vercel-labs/skills](https://github.com/vercel-labs/skills) · [上游目录](https://github.com/vercel-labs/skills/tree/main/skills/find-skills) · [核对时的 SKILL.md（97dc0683）](https://github.com/vercel-labs/skills/blob/97dc068369c333513f644050f39315cb745d73d4/skills/find-skills/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)

<a id="skill-creator"></a>

### 编写和改进技能

`skill-creator`　把反复交给 AI 的任务写成有触发条件的技能说明，准备正反例，比较使用技能前后的结果。

**使用前请核对工具与权限**

**示例请求**

> 把我每周整理工作周报的流程做成一个中文 Skill。先拟定适用范围，再用一条正常周报和一条只想聊天的反例检查是否该触发。

- **适用环境**　Claude Code
- **准备**　提供真实任务样本和验收条件。自动评测可能需要额外运行工具或模型额度。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　同时测试容易误触发的相近需求。不要在样例里留下客户名、密钥或私人数据。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/skill-creator) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)

<a id="writing-skills"></a>

### 用反例测试技能说明

`writing-skills`　为技能设计容易误解的请求，对照有无技能时的表现，修正含糊规则。

**使用前请核对工具与权限**

**示例请求**

> 测试这份周报技能，看看它能否区分已完成和准备做的工作。给出一个反例、两次输出差异及最小修改。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　加入不应触发该技能的普通对话。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/writing-skills) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)

<a id="diagnosing-superpowers"></a>

### 复盘 AI 工作过程

`diagnosing-superpowers`　根据会话记录回看重复劳动、偏离计划或过早宣布完成的原因。

**使用前请核对工具与权限**

**示例请求**

> 检查我提供的脱敏开发记录，指出第一次偏离计划的环节、相应证据和下次可以提前检查的事项。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　把可观察行为与推测原因分开。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/diagnosing-superpowers) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)

<a id="evaluate-skill"></a>

### 评估本地技能

`evaluate-skill`　按使用场景评估技能说明和执行表现，查找触发不准或交付遗漏的问题。

**使用前请核对工具与权限**

**示例请求**

> 用这份中文会议技能跑一组虚构提问，分别测试改期、责任人不明和普通闲聊，逐项列出预期与实际差异。

- **适用环境**　Codex · Plugin Eval
- **准备**　本地待评估的技能、典型任务和期望结果，先确认评估脚本的依赖。
- **用法**　查看 Plugin Eval 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　记录所用版本和测试范围，不要只看总分。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI Codex
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/plugin-eval/skills/evaluate-skill) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/plugin-eval/skills/evaluate-skill/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)

<a id="improve-skill"></a>

### 根据评估改进技能

`improve-skill`　把技能评测中反复出现的问题转成具体的指令改写和验证建议。

**使用前请核对工具与权限**

**示例请求**

> 根据这份评测反馈找出最值得改的两句说明，分别提供修订前后对比和回归用例，先不覆盖原文件。

- **适用环境**　Codex · Plugin Eval
- **准备**　本地待评估的技能、典型任务和期望结果，先确认评估脚本的依赖。
- **用法**　查看 Plugin Eval 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　保留之前已通过的正常场景。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI Codex
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/plugin-eval/skills/improve-skill) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/plugin-eval/skills/improve-skill/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)

<a id="metric-pack-designer"></a>

### 设计技能评估标准

`metric-pack-designer`　为团队常用任务定义可重复判断的评分维度、证据和失败条件。

**使用前请核对工具与权限**

**示例请求**

> 为周报整理技能设计一组评分规则，涵盖数据可追溯、保留未知项和禁止捏造进度，每项给正反例。

- **适用环境**　Codex · Plugin Eval
- **准备**　本地待评估的技能、典型任务和期望结果，先确认评估脚本的依赖。
- **用法**　查看 Plugin Eval 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　不同评审者应能据此获得一致判断。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI Codex
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/plugin-eval/skills/metric-pack-designer) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/plugin-eval/skills/metric-pack-designer/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回技能管理](#cat-skills) · [返回首页](../README.md)
