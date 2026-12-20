# 协作效率 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 24 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[协作效率](#cat-team)

<a id="cat-team"></a>

## 协作效率

[合并查看近期日程](#gws-calendar-agenda) · [快速梳理未读邮件](#gws-gmail-triage) · [把讨论整理成 Notion 知识库](#notion-knowledge-capture) · [邮件转待办](#gws-workflow-email-to-task) · [汇总 Notion 资料并标注出处](#notion-research-documentation) · [会前收集资料](#gws-workflow-meeting-prep) · [生成每日站会摘要](#gws-workflow-standup-report) · [协作撰写与读者测试](#doc-coauthoring) · [预留专注时间](#recipe-block-focus-time) · [查找共同空档](#recipe-find-free-time) · [安排一周工作](#recipe-plan-weekly-schedule) · [排查过期待办](#recipe-review-overdue-tasks) · [核对线上会议出席](#recipe-review-meet-participants) · [起草团队内部简报](#internal-comms) · [把排期表转成日程](#recipe-create-events-from-sheet) · [调整会议时间](#recipe-reschedule-meeting) · [管理 Markdown 任务清单](#task-management) · [整理标准操作步骤](#process-doc) · [编写重复任务操作手册](#runbook) · [汇总项目周进度](#status-report) · [准备客户沟通提纲](#call-prep) · [把通话整理成跟进邮件](#call-summary) · [利用 Notion 准备会议](#notion-meeting-intelligence) · [用 Dropbox 收集文件](#collect-files-with-request)

<a id="gws-calendar-agenda"></a>

### 合并查看近期日程

`gws-calendar-agenda`　把多个 Google 日历里的安排放到同一个时间表中，便于发现冲突。

**使用前请核对工具与权限**

**示例请求**

> 只读查看我选中的两个日历，用上海时间列出未来两天的会议，把重叠和没有缓冲的时段标出来。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　检查全天事件和跨时区安排。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/gws-calendar-agenda) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-calendar-agenda/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="gws-gmail-triage"></a>

### 快速梳理未读邮件

`gws-gmail-triage`　按发件人、主题和日期浏览未读摘要，筛出今天优先处理的邮件。

**使用前请核对工具与权限**

**示例请求**

> 查看最近两天的未读邮件标题，按需要回复、仅供参考和不确定分组。保持未读状态，不代发回复。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　标题不足以判断时保留为待确认。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/gws-gmail-triage) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-gmail-triage/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="notion-knowledge-capture"></a>

### 把讨论整理成 Notion 知识库

`notion-knowledge-capture`　把对话里的决定、操作步骤和常见问题整理成 Notion 页面，关联原始资料和已有条目。

**使用前请核对工具与权限**

**示例请求**

> 把这段客服答疑整理成 Notion 新人常见问题，按用户提问、处理步骤和例外情况分组。先查有没有重复页面，再给我看更新草稿。

- **适用环境**　Codex · Notion
- **准备**　需连接 Notion 并能查看相关页面，保存时需目标页面的写入权限。
- **用法**　在 Codex 的插件目录查找 Notion，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　先核对目标知识库和现有条目，区分已定结论和仍在讨论的建议。
- **费用**　需核对 Codex 账户和插件的使用条件。还需相应服务账号，功能和费用取决于服务方案。
- **作者或维护方**　Notion 插件（未署名）
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/notion/skills/notion-knowledge-capture) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/notion/skills/notion-knowledge-capture/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="gws-workflow-email-to-task"></a>

### 邮件转待办

`gws-workflow-email-to-task`　把需要跟进的 Gmail 邮件变成可以回到原文的任务。

**使用前请核对工具与权限**

**示例请求**

> 从我选中的邮件提取待办，保留原信链接。先预览标题和期限，等确认后再写进任务清单。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　不要把发信日期当成截止日。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/gws-workflow-email-to-task) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-workflow-email-to-task/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="notion-research-documentation"></a>

### 汇总 Notion 资料并标注出处

`notion-research-documentation`　跨多个 Notion 页面查找资料，整理成比较表、简报或调研报告，让每个关键结论都能追溯到原文。

**使用前请核对工具与权限**

**示例请求**

> 从 Notion 里找出最近三次产品复盘，比较每次提到的用户流失原因和改进结果。给每条结论附原文链接，单列缺少数据的判断。

- **适用环境**　Codex · Notion
- **准备**　需连接 Notion 并有来源页面的读取权限，写回报告还需编辑权限。
- **用法**　在 Codex 的插件目录查找 Notion，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　检查引用链接是否对应实际论据。多份记录说法不一致时，保留各自日期和出处。
- **费用**　需核对 Codex 账户和插件的使用条件。还需相应服务账号，功能和费用取决于服务方案。
- **作者或维护方**　Notion 插件（未署名）
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/notion/skills/notion-research-documentation) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/notion/skills/notion-research-documentation/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="gws-workflow-meeting-prep"></a>

### 会前收集资料

`gws-workflow-meeting-prep`　从下一场会议的日程中整理议程、参会信息与关联文件。

**使用前请核对工具与权限**

**示例请求**

> 请整理明天产品会的议程、相关文件和三个待确认问题，不发送邀请。权限不足的文件只保留标题。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　核对是否选中正确的会议与最新文档。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/gws-workflow-meeting-prep) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-workflow-meeting-prep/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="gws-workflow-standup-report"></a>

### 生成每日站会摘要

`gws-workflow-standup-report`　把当天会议与未关闭任务合在一起，为团队站会准备发言。

**使用前请核对工具与权限**

**示例请求**

> 用今天的会议和待办起草一段 60 秒站会发言，分出计划事项和需要协助的地方，先不发布。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　日历上的安排不能证明任务已经完成。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/gws-workflow-standup-report) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/gws-workflow-standup-report/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="doc-coauthoring"></a>

### 协作撰写与读者测试

`doc-coauthoring`　先明确读者和目标，再逐节打磨提案、需求说明或入门指南，最后用新读者的问题找出遗漏。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 和我一起写开源项目的中文入门指南。先问清目标读者和运行环境，再分节起草，最后用五个新手常问的问题检验文档能否独立解答。

- **适用环境**　Claude Code
- **准备**　准备背景资料，读者测试可用独立会话或子代理。
- **用法**　该目录未明确标出单独授权。先从原仓库了解工作方法，使用或分发前确认作者的许可范围。
- **检查结果**　测试时只提供成稿和问题，避免对话背景掩盖文档中漏写的步骤。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/doc-coauthoring/SKILL.md)
- **许可**　未明确许可　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-block-focus-time"></a>

### 预留专注时间

`recipe-block-focus-time`　在日历中为需要深度工作的任务安排周期性时间块。

**使用前请核对工具与权限**

**示例请求**

> 下个月每周找两个连续 90 分钟的早晨用于写作，避开现有会议。列出拟安排的时间，等我确认再建日程。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　确认有效日期范围和重复规则。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-block-focus-time) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-block-focus-time/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-find-free-time"></a>

### 查找共同空档

`recipe-find-free-time`　按参会人的忙闲情况找出适合安排会议的时间。

**使用前请核对工具与权限**

**示例请求**

> 查下周三位同事共同空闲的 30 分钟时段，给我三种选择，只使用忙闲信息，不发送邀请。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　检查每个人所在时区的工作时间。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-find-free-time) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-find-free-time/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-plan-weekly-schedule"></a>

### 安排一周工作

`recipe-plan-weekly-schedule`　从现有日程里找到可用时段，为下周任务安排合理顺序。

**使用前请核对工具与权限**

**示例请求**

> 请检查下周日历空档，给两次写作、一次评审和一次复盘安排时间，先给建议，暂不改日历。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　留出会议之间的切换时间。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-plan-weekly-schedule) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-plan-weekly-schedule/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-review-overdue-tasks"></a>

### 排查过期待办

`recipe-review-overdue-tasks`　从 Google Tasks 提取已经到期但未完成的工作。

**使用前请核对工具与权限**

**示例请求**

> 按逾期天数整理我指定清单的未完成任务，附任务标题和原日期，另列没有截止日期的事项。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　区分已结束的重复任务和下一次任务。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-review-overdue-tasks) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-review-overdue-tasks/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-review-meet-participants"></a>

### 核对线上会议出席

`recipe-review-meet-participants`　按 Meet 记录汇总参与情况，核对会议重连和实际时长。

**使用前请核对工具与权限**

**示例请求**

> 汇总指定培训的出席人数和时长分布，同一人多次进入要去重。只给匿名汇总，不公开个人记录。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　检查重复设备和无法识别的访客。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-review-meet-participants) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-review-meet-participants/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="internal-comms"></a>

### 起草团队内部简报

`internal-comms`　将项目动态转成适合不同内部读者的更新、答疑或说明。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 把这周的更新改写成给同事看的内部简报，先讲变化和影响，再列两条需要反馈的问题。不要对外发送。

- **适用环境**　Claude Code
- **准备**　沟通对象、渠道、已核实的事实和所需格式。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　核对项目状态与可公开范围。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/internal-comms) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/internal-comms/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-create-events-from-sheet"></a>

### 把排期表转成日程

`recipe-create-events-from-sheet`　将 Google 表格中的课程或活动日期映射为日历事件。

**使用前请核对工具与权限**

**示例请求**

> 读取这张课程表，预览每行准备创建的日历事件。标记时间不合法和疑似重复的行，等我确认后再创建。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　检查起止时间、时区和重复导入。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-create-events-from-sheet) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-create-events-from-sheet/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="recipe-reschedule-meeting"></a>

### 调整会议时间

`recipe-reschedule-meeting`　检查改期对参会人和现有邀请的影响，准备更新会议信息。

**使用前请核对工具与权限**

**示例请求**

> 计划把本周评审推迟一天，先核对与会者空档、更新范围和拟发送的改期说明，暂不修改会议。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　确认只改本次还是整个周期。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-reschedule-meeting) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-reschedule-meeting/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="task-management"></a>

### 管理 Markdown 任务清单

`task-management`　把待办整理到共享的 TASKS.md，区分负责人、状态与下一步动作。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 按这份会议记录更新任务清单草稿，去掉重复描述，保留旧任务编号，负责人不明确的留空。

- **适用环境**　Claude Cowork · productivity
- **准备**　已有任务、计划和截止时间，确认哪些记录可以改动。
- **用法**　从上游找到 productivity 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查已完成的条目有没有被重复打开。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/productivity/skills/task-management) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/productivity/skills/task-management/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="process-doc"></a>

### 整理标准操作步骤

`process-doc`　将散乱口述转成可交接的流程，写清输入、执行人和检查点。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 将活动报名操作录音的文字稿整理成新人可用的说明，列出材料准备、确认步骤和异常处理。

- **适用环境**　Claude Cowork · operations
- **准备**　目前的流程记录、相关人员分工、期限及限制。
- **用法**　从上游找到 operations 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　找第一次接触流程的人试走一遍。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/process-doc) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/process-doc/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="runbook"></a>

### 编写重复任务操作手册

`runbook`　把例行工作的前提条件、操作顺序和故障处理写到一起。

**使用前请核对工具与权限**

**示例请求**

> 把月末网站内容检查写成一份值班手册，每一步列预期结果、异常表现以及需要联系的人。

- **适用环境**　Claude Cowork · operations
- **准备**　目前的流程记录、相关人员分工、期限及限制。
- **用法**　从上游找到 operations 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　避免在步骤中直接放登录凭据。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/runbook) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/runbook/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="status-report"></a>

### 汇总项目周进度

`status-report`　将当前指标、进展、风险和负责人整理成一页状态报告。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 请根据给出的项目看板写一份周报，区分已交付和进行中。列出下周最重要的两个依赖，不编完成率。

- **适用环境**　Claude Cowork · operations
- **准备**　目前的流程记录、相关人员分工、期限及限制。
- **用法**　从上游找到 operations 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　每个阻碍都要有原始记录或明确标为推测。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/status-report) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/status-report/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="call-prep"></a>

### 准备客户沟通提纲

`call-prep`　根据上次纪要和当前目标，整理参会角色、遗留问题与本次提问。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 用两次沟通的脱敏记录准备 20 分钟需求澄清会，先列已确认内容，避免再问对方已经回答的问题。

- **适用环境**　Claude Cowork · sales
- **准备**　获准使用的客户背景、会议记录和行动项。
- **用法**　从上游找到 sales 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　核对上次未决事项是否已有结论。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/sales/skills/call-prep) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/call-prep/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="call-summary"></a>

### 把通话整理成跟进邮件

`call-summary`　将沟通记录转成简短的外部确认稿，区分双方行动和仍需确认的约定。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 把这份合作沟通笔记写成一封跟进邮件草稿，列出各自的下一步和争议项。删掉内部评价，不发送。

- **适用环境**　Claude Cowork · sales
- **准备**　获准使用的客户背景、会议记录和行动项。
- **用法**　从上游找到 sales 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　对外表达不能包含未经承诺的交付时间。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/sales/skills/call-summary) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/call-summary/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="notion-meeting-intelligence"></a>

### 利用 Notion 准备会议

`notion-meeting-intelligence`　从相关页面和上次讨论提取会议目标、未完成任务以及决策背景。

**使用前请核对工具与权限**

**示例请求**

> 为明天版本评审整理一页会前材料，列出三项要做决定的问题和对应的 Notion 原始页面，暂不写回。

- **适用环境**　Codex · Notion
- **准备**　已连接的 Notion 工作区和允许访问的源页面，写入前核对目标。
- **用法**　查看 Notion 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　核对上次决定和后续更新有无冲突。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Notion 插件（未署名）
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/notion/skills/notion-meeting-intelligence) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/notion/skills/notion-meeting-intelligence/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)

<a id="collect-files-with-request"></a>

### 用 Dropbox 收集文件

`collect-files-with-request`　通过文件请求收集他人上传的材料，规划目标路径和截止时间。

**使用前请核对工具与权限**

**示例请求**

> 为活动照片征集准备一个文件请求草案，说明提交格式、接收目录和截止时间，不实际创建或发送链接。

- **适用环境**　Codex · Dropbox
- **准备**　连接 Dropbox 并指定授权的文件夹，确认分享对象及可见范围。
- **用法**　查看 Dropbox 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　核对上传范围、目标文件夹与可见性。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Dropbox
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/dropbox/skills/collect-files-with-request) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/dropbox/skills/collect-files-with-request/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回协作效率](#cat-team) · [返回首页](../README.md)
