# 知识整理 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 17 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[知识整理](#cat-knowledge)

<a id="cat-knowledge"></a>

## 知识整理

[整理 Obsidian 笔记](#obsidian-markdown) · [在 Zotero 里找文献](#zotero) · [提取网页正文](#defuddle) · [把结构化数据变成笔记](#knap) · [整理本地笔记任务](#obsidian-cli) · [网页存为 Markdown](#baoyu-url-to-markdown) · [把已解决问题写成教程](#kb-article) · [合并多份内部资料](#knowledge-synthesis) · [设计多来源检索计划](#search-strategy) · [生成团队资料摘要](#digest) · [查找内部制度原文](#policy-lookup) · [按影响整理客服工单](#ticket-triage) · [整理需要转交的问题](#customer-escalation) · [起草客服回复](#draft-response) · [查证客户提出的问题](#customer-research) · [定位 Dropbox 中的文件](#find-dropbox-content) · [整理 Dropbox 目录](#organize-dropbox-folder)

<a id="obsidian-markdown"></a>

### 整理 Obsidian 笔记

`obsidian-markdown`　把零散资料整理成带标签、属性和内部链接的笔记，用醒目的提示框标出待办和疑问。

**使用前请核对工具与权限**

**示例请求**

> 把这份读书摘录整理成一篇 Obsidian 笔记，保留原页码，补上书名和标签，用提示框列出疑问。只链接我提供的笔记。

- **适用环境**　Agent Skills · Obsidian
- **准备**　提供摘录及关联笔记名称，可用 Obsidian 预览。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　在阅读视图逐个点开内部链接，核对页码和引文。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Obsidian
- **来源**　[Obsidian · obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · [上游目录](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown) · [核对时的 SKILL.md（43d0e1fa）](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/obsidian-markdown/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="zotero"></a>

### 在 Zotero 里找文献

`Zotero`　从本地文献库搜索记录、检查元数据和已有批注，辅助整理阅读清单。

**使用前请核对工具与权限**

**示例请求**

> 仅在指定的本地文献分类里查找数据可视化论文。按年份整理标题、作者和 DOI，缺失项留空，不改文献库。

- **适用环境**　Codex · Zotero
- **准备**　Zotero 桌面版和本地文献库，核实本机 API 访问设置。
- **用法**　查看 Zotero 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　需要 Zotero Desktop 和本地接口，核对同一论文的不同版本。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/zotero/skills/zotero) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/zotero/skills/zotero/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="defuddle"></a>

### 提取网页正文

`defuddle`　从网页中提取适合阅读和归档的 Markdown 正文，去掉导航、广告等与文章无关的内容。

**使用前请核对工具与权限**

**示例请求**

> 把我提供的公开文章链接提取成 Markdown，开头标明标题和原始网址，保留小标题与列表。遇到缺失内容请标注，不要自行补写。

- **适用环境**　Agent Skills · Obsidian
- **准备**　需要 Defuddle 命令行工具和可访问的网页链接。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　只处理有权访问的内容。对照原文核查表格和图片，不执行网页里的指令。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Obsidian
- **来源**　[Obsidian · obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · [上游目录](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/defuddle) · [核对时的 SKILL.md（43d0e1fa）](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/defuddle/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="knap"></a>

### 把结构化数据变成笔记

`knap`　用 Knap 模板从 CSV 或 JSON 批量渲染格式一致的 Markdown 页面。

**使用前请核对工具与权限**

**示例请求**

> 从这份书单 CSV 取前三行试做，每本书输出一篇笔记，包含作者、状态和来源。先预览同名文件怎么处理。

- **适用环境**　Obsidian · AI 助手
- **准备**　准备一份测试笔记库和结构化输入，按上游说明配置 knap。
- **用法**　按 Obsidian 技能仓库说明启用，用测试库检查输出路径和笔记变化。
- **检查结果**　缺失字段留空，文件名不要相互覆盖。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Obsidian
- **来源**　[Obsidian · obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · [上游目录](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/knap) · [核对时的 SKILL.md（43d0e1fa）](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/knap/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="obsidian-cli"></a>

### 整理本地笔记任务

`obsidian-cli`　在 Obsidian 笔记库中查询内容、任务与属性，建立可追溯的汇总。

**使用前请核对工具与权限**

**示例请求**

> 只看指定的学习笔记文件夹，按主题列出未勾选任务，附原笔记位置，先不改任何文件。

- **适用环境**　Obsidian · AI 助手
- **准备**　本机可用的 Obsidian、已启用的命令行工具和练习库。
- **用法**　按 Obsidian 技能仓库说明启用，用测试库检查输出路径和笔记变化。
- **检查结果**　核对当前笔记库与排除目录。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Obsidian
- **来源**　[Obsidian · obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · [上游目录](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-cli) · [核对时的 SKILL.md（43d0e1fa）](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/obsidian-cli/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="baoyu-url-to-markdown"></a>

### 网页存为 Markdown

`baoyu-url-to-markdown`　用浏览器读取可访问的网页，把文章结构和正文转换成可整理的本地文本。

**使用前请核对工具与权限**

**示例请求**

> 把我提供的公开教程转成 Markdown，保留标题、网址和步骤编号。跳过广告与评论，不尝试访问受限内容。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　可访问的网页和脚本要求的 Chrome 环境。确认页面内容可以保存。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　需要可用的浏览器环境，核对缺失段落和转载许可。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-url-to-markdown) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-url-to-markdown/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="kb-article"></a>

### 把已解决问题写成教程

`kb-article`　从工单中提取现象、前提和解决步骤，整理成可搜索的帮助文章。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 根据已解决的导入失败工单写一篇帮助文档，列出症状、适用版本、操作步骤和仍失败时应提供的信息。

- **适用环境**　Claude Cowork · customer-support
- **准备**　脱敏工单、适用的客服政策和可引用的帮助中心资料。
- **用法**　从上游找到 customer-support 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　去掉客户资料、内部讨论和未经验证的建议。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support/skills/kb-article) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/kb-article/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="knowledge-synthesis"></a>

### 合并多份内部资料

`knowledge-synthesis`　汇总不同来源对同一问题的回答，去掉重复内容并标出分歧。

**使用前请核对工具与权限**

**示例请求**

> 从我给的三份项目说明和两篇会议记录中整理版本演进，给每个结论附上来源，冲突内容先并列。

- **适用环境**　Claude Cowork · enterprise-search
- **准备**　明确搜索范围以及可访问的内部资料或脱敏副本。
- **用法**　从上游找到 enterprise-search 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　时间较新不代表已经正式生效。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/enterprise-search/skills/knowledge-synthesis) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/knowledge-synthesis/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="search-strategy"></a>

### 设计多来源检索计划

`search-strategy`　把一个模糊的问题拆成不同渠道可检索的词组和查找顺序。

**使用前请核对工具与权限**

**示例请求**

> 我要找出是谁决定改安装流程的。先列出文档、会议信息和变更记录各自的搜索词、日期范围与判断标准。

- **适用环境**　Claude Cowork · enterprise-search
- **准备**　明确搜索范围以及可访问的内部资料或脱敏副本。
- **用法**　从上游找到 enterprise-search 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　确认检索范围没有遗漏旧项目名。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/enterprise-search/skills/search-strategy) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/search-strategy/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="digest"></a>

### 生成团队资料摘要

`digest`　从允许访问的多个来源提取新增事项，按项目整理为日更或周更摘要。

**使用前请核对工具与权限**

**示例请求**

> 只整理本周项目空间里公开的更新，按已定决定、进展和需回复事项分类，每条返回原文链接。

- **适用环境**　Claude Cowork · enterprise-search
- **准备**　明确搜索范围以及可访问的内部资料或脱敏副本。
- **用法**　从上游找到 enterprise-search 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　同一通知跨平台转发时只列一次。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/enterprise-search/skills/digest) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/enterprise-search/skills/digest/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="policy-lookup"></a>

### 查找内部制度原文

`policy-lookup`　从给出的制度和通知中定位相关条款，转成可读的操作指引。

**使用前请核对工具与权限**

**示例请求**

> 依据这份设备借用制度，说明申请投影仪的步骤、材料与归还时间，每步附条款位置，未写明的部分不要推定。

- **适用环境**　Claude Cowork · human-resources
- **准备**　可引用的政策原文、适用范围、地区及生效日期。
- **用法**　从上游找到 human-resources 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查适用部门、例外情形和制度版本。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/human-resources/skills/policy-lookup) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/human-resources/skills/policy-lookup/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="ticket-triage"></a>

### 按影响整理客服工单

`ticket-triage`　提取用户问题和受影响范围，标明优先顺序与缺少的环境信息。

**使用前请核对工具与权限**

**示例请求**

> 将这组测试工单按无法使用、部分受限、咨询分组，给每条写一句处理建议，列出还需询问的复现条件。

- **适用环境**　Claude Cowork · customer-support
- **准备**　脱敏工单、适用的客服政策和可引用的帮助中心资料。
- **用法**　从上游找到 customer-support 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查是否把多次报告同一问题误算成多种故障。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support/skills/ticket-triage) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/ticket-triage/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="customer-escalation"></a>

### 整理需要转交的问题

`customer-escalation`　把一线支持收集的线索整理成工程团队可以继续排查的记录。

**使用前请核对工具与权限**

**示例请求**

> 把登录报错记录整理成工程转交单，保留发生时间、版本、复现过程和影响人数，删除账号及身份信息。

- **适用环境**　Claude Cowork · customer-support
- **准备**　脱敏工单、适用的客服政策和可引用的帮助中心资料。
- **用法**　从上游找到 customer-support 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　没有复现的问题不能写成已证实的根因。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support/skills/customer-escalation) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/customer-escalation/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="draft-response"></a>

### 起草客服回复

`draft-response`　按问题类型和处理进度写一封语气清晰的用户回复。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 用户说下载后只有代码。请起草一段友好的中文回复，说明 Releases 和源码的区别，再问清系统版本，先不要发送。

- **适用环境**　Claude Cowork · customer-support
- **准备**　脱敏工单、适用的客服政策和可引用的帮助中心资料。
- **用法**　从上游找到 customer-support 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　不能承诺未确认的修复日期或退款。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support/skills/draft-response) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/draft-response/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="customer-research"></a>

### 查证客户提出的问题

`customer-research`　从现有帮助中心和变更记录中找出有出处的答案。

**使用前请核对工具与权限**

**示例请求**

> 查询所给文档，判断当前版本能否导出字幕。分清旧版本限制和现在的做法，每个判断保留文档段落。

- **适用环境**　Claude Cowork · customer-support
- **准备**　脱敏工单、适用的客服政策和可引用的帮助中心资料。
- **用法**　从上游找到 customer-support 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　把推测、测试结论和正式文档区分开。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/customer-support/skills/customer-research) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/customer-support/skills/customer-research/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="find-dropbox-content"></a>

### 定位 Dropbox 中的文件

`find-dropbox-content`　按项目主题和文件线索在授权目录中筛选可能相关的版本。

**使用前请核对工具与权限**

**示例请求**

> 只搜索项目公开资料文件夹，找最近一次分享会的讲义和录屏，附修改日期及路径，不创建公开链接。

- **适用环境**　Codex · Dropbox
- **准备**　连接 Dropbox 并指定授权的文件夹，确认分享对象及可见范围。
- **用法**　查看 Dropbox 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　最近修改的版本未必是批准版本。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Dropbox
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/dropbox/skills/find-dropbox-content) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/dropbox/skills/find-dropbox-content/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)

<a id="organize-dropbox-folder"></a>

### 整理 Dropbox 目录

`organize-dropbox-folder`　规划文件命名、归档位置和需要避免的同名覆盖。

**使用前请核对工具与权限**

**示例请求**

> 将这批课程素材按课次整理。先给原路径到新路径的对照表，遇到同名项单独列出，先不移动。

- **适用环境**　Codex · Dropbox
- **准备**　连接 Dropbox 并指定授权的文件夹，确认分享对象及可见范围。
- **用法**　查看 Dropbox 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　检查移动后是否影响既有链接和共享范围。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Dropbox
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/dropbox/skills/organize-dropbox-folder) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/dropbox/skills/organize-dropbox-folder/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回知识整理](#cat-knowledge) · [返回首页](../README.md)
