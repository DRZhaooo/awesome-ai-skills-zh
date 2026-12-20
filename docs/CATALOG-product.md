# 产品项目 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 16 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[产品项目](#cat-product)

<a id="cat-product"></a>

## 产品项目

[把想法问清楚](#brainstorming) · [设计用户访谈](#user-research) · [拆分实施步骤](#writing-plans) · [按方案落地功能](#executing-plans) · [分析用户流失原因](#churn-prevention) · [设计首次使用引导](#onboarding) · [简化注册表单](#signup) · [复查页面操作路径](#cro) · [合并用户反馈](#synthesize-research) · [编写产品需求文档](#write-spec) · [调整产品路线图](#roadmap-update) · [计划一轮短期开发](#sprint-planning) · [按读者写进度说明](#stakeholder-update) · [检查团队排期容量](#capacity-plan) · [整理变更申请](#change-request) · [把 Notion 需求拆成任务](#notion-spec-to-implementation)

<a id="brainstorming"></a>

### 把想法问清楚

`brainstorming`　在动手之前梳理目标用户、使用场景和限制，收敛成可评审的方案。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 我想做一款帮新手选 GitHub 安装包的工具。先每次问一个最关键的问题，再给两种做法和第一版范围。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　是否能说清谁在什么情形下会用它。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/brainstorming) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="user-research"></a>

### 设计用户访谈

`user-research`　从目标问题反推访谈对象、任务和开放式提问，减少引导性问题。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 我想知道 Mac 新手为什么不会运行开源项目。请列一份 20 分钟访谈提纲，先观察操作，再请用户解释。

- **适用环境**　Claude Cowork · design
- **准备**　设计稿、交互状态或界面文案，以及产品使用场景。
- **用法**　从上游找到 design 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　不要把偏好的解决方案写进提问。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/user-research) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/user-research/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="writing-plans"></a>

### 拆分实施步骤

`writing-plans`　从明确的需求说明中列出可独立验证的小任务、交付物和先后顺序。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 根据这份导入功能说明，把第一版拆成不超过六步，列出每步要改的文件和验收方法，先不动代码。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　每个步骤都应有可观察的完成标志。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/writing-plans) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="executing-plans"></a>

### 按方案落地功能

`executing-plans`　对照书面计划逐项实施，在依赖不齐或验证失败时记录阻碍。

**使用前请核对工具与权限**

**示例请求**

> 按这份计划只做前两项，每完成一项都跑对应测试。遇到假设不成立就停下，说明待决定的地方。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　比对实际改动与约定范围。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/executing-plans) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="churn-prevention"></a>

### 分析用户流失原因

`churn-prevention`　把取消原因分为产品问题、使用频次和成本，设计有针对性的改进。

**使用前请核对工具与权限**

**示例请求**

> 请将匿名退订反馈按主因分组，为高频问题设计可验证的改进方案。保留直接退出入口。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　不要从少数留言推断所有流失者的动机。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/churn-prevention) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/churn-prevention/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="onboarding"></a>

### 设计首次使用引导

`onboarding`　找出新用户第一次获得实际结果前遇到的阻碍。

**使用前请核对工具与权限**

**示例请求**

> 第一次打开这个工具的人只想压缩一张图片。请设计最短引导路径，指出哪些配置可在完成后再问。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　用新用户状态重走流程。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/onboarding) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/onboarding/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="signup"></a>

### 简化注册表单

`signup`　逐项检查注册字段的必要性，减少首次使用前的填写负担。

**使用前请核对工具与权限**

**示例请求**

> 审查这张注册表，把信息分为现在必须、可后补和可删除三组，为必填字段写一句说明。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　核对每个保留字段是否真的需要。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/signup) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/signup/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="cro"></a>

### 复查页面操作路径

`cro`　分析页面上的说明、输入框和按钮，找出用户可能中途退出的原因。

**使用前请核对工具与权限**

**示例请求**

> 在这个软件下载页里找出最容易让人选错版本的三处设计，给修改方案并说明要观察什么信号。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　没有行为数据时将结论标成假设。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/cro) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/cro/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="synthesize-research"></a>

### 合并用户反馈

`synthesize-research`　将访谈、问卷和意见归纳成主题，保留反例与证据。

**使用前请核对工具与权限**

**示例请求**

> 用八条匿名反馈提炼三个核心问题，为每条问题附原文编号、反例和一个后续验证动作。

- **适用环境**　Claude Cowork · product-management
- **准备**　产品背景、目标用户、现阶段约束和可核对的研究或项目记录。
- **用法**　从上游找到 product-management 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　区分反馈次数和独立受访人数。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/synthesize-research) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/synthesize-research/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="write-spec"></a>

### 编写产品需求文档

`write-spec`　把一条功能设想转化为目标、非目标、行为细节与验收条件。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 为「从 GitHub 链接找到 Mac 安装包」写第一版需求文档，覆盖无发布记录、多个芯片版本和链接失效的情况。

- **适用环境**　Claude Cowork · product-management
- **准备**　产品背景、目标用户、现阶段约束和可核对的研究或项目记录。
- **用法**　从上游找到 product-management 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　异常流程和不支持的情况也要有验收条件。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/write-spec) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/write-spec/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="roadmap-update"></a>

### 调整产品路线图

`roadmap-update`　结合反馈、投入和前置条件重新安排功能优先级。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 现有搜索、收藏和导入三项功能待做，每周只有两晚开发时间。排出四周路线和暂缓项，说明取舍。

- **适用环境**　Claude Cowork · product-management
- **准备**　产品背景、目标用户、现阶段约束和可核对的研究或项目记录。
- **用法**　从上游找到 product-management 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　新任务加入时说明会挤掉什么。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/roadmap-update) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/roadmap-update/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="sprint-planning"></a>

### 计划一轮短期开发

`sprint-planning`　按可用时间和依赖拆解一次迭代的任务、目标及候补范围。

**使用前请核对工具与权限**

**示例请求**

> 两名成员下周各有两天可用，帮我们规划本轮网站更新，列出最小目标、依赖、验收条件和可延后任务。

- **适用环境**　Claude Cowork · product-management
- **准备**　产品背景、目标用户、现阶段约束和可核对的研究或项目记录。
- **用法**　从上游找到 product-management 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　留出评审和修复时间。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/sprint-planning) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/sprint-planning/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="stakeholder-update"></a>

### 按读者写进度说明

`stakeholder-update`　根据对象关心的问题，调整同一份项目更新的细节和语气。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 根据这一周的进度写两个短版本，一个给项目负责人，一个给试用者。分别说明风险和需要的决定。

- **适用环境**　Claude Cowork · product-management
- **准备**　产品背景、目标用户、现阶段约束和可核对的研究或项目记录。
- **用法**　从上游找到 product-management 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　两个版本里的承诺和日期要一致。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/stakeholder-update) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/stakeholder-update/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="capacity-plan"></a>

### 检查团队排期容量

`capacity-plan`　按角色和可投入工时找出工作量过高的阶段。

**使用前请核对工具与权限**

**示例请求**

> 用这张排班表算出未来三周的可用工时，扣除假期和固定例会，指出最可能耽误交付的依赖。

- **适用环境**　Claude Cowork · operations
- **准备**　目前的流程记录、相关人员分工、期限及限制。
- **用法**　从上游找到 operations 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　兼职与跨项目安排不能重复记入可用时间。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/capacity-plan) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/capacity-plan/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="change-request"></a>

### 整理变更申请

`change-request`　说明为什么要改、会影响谁，以及失败后如何恢复。

**使用前请核对工具与权限**

**示例请求**

> 为切换文档网站框架写一份变更申请，列出影响页面、验收方法、回退条件与谁需要确认。

- **适用环境**　Claude Cowork · operations
- **准备**　目前的流程记录、相关人员分工、期限及限制。
- **用法**　从上游找到 operations 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查回退步骤是否保留旧网址与旧文件。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations/skills/change-request) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/operations/skills/change-request/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)

<a id="notion-spec-to-implementation"></a>

### 把 Notion 需求拆成任务

`notion-spec-to-implementation`　从产品规格提取工作项、验收条件和进度安排，关联原始需求。

**使用前请核对工具与权限**

**示例请求**

> 将这份 Notion 搜索功能说明拆成一周内可完成的任务，列出依赖和验收标准，先生成草案，不直接分派。

- **适用环境**　Codex · Notion
- **准备**　已连接的 Notion 工作区和允许访问的源页面，写入前核对目标。
- **用法**　查看 Notion 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　逐条检查是否存在无来源的新增需求。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Notion 插件（未署名）
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/notion/skills/notion-spec-to-implementation) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/notion/skills/notion-spec-to-implementation/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回产品项目](#cat-product) · [返回首页](../README.md)
