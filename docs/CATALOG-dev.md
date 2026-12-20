# 开发测试 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 47 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[开发测试](#cat-dev)

<a id="cat-dev"></a>

## 开发测试

[检查网页易用性](#web-design-guidelines) · [优化 PostgreSQL 查询](#supabase-postgres-best-practices) · [撰写拉取请求](#antfu-create-pr) · [组织手机应用的页面跳转](#expo-router) · [排查 React 页面卡顿](#vercel-react-best-practices) · [搭建 Supabase 数据功能](#supabase) · [整理仓库反馈](#antfu-issue-triage) · [处理弱网和加载失败](#expo-data-fetching) · [重构 React 组件接口](#vercel-composition-patterns) · [精简代码变更](#antfu-simplify) · [统一移动端主题](#expo-design-system) · [测试本地网页](#webapp-testing) · [定位故障根因](#systematic-debugging) · [优化移动端列表](#vercel-react-native-skills) · [规划依赖升级](#antfu-upgrade-deps) · [设计原生应用界面](#expo-native-ui) · [先写失败测试](#test-driven-development) · [为 React 页面加过渡](#vercel-react-view-transitions) · [搭建项目文档站](#vitepress) · [设计手机操作反馈](#expo-animation) · [逐条核对评审建议](#receiving-code-review) · [编写前端单元测试](#vitest) · [将网页迁移到移动端](#expo-web-to-native) · [排查网页交互和布局问题](#frontend-testing-debugging) · [准备代码评审](#requesting-code-review) · [制作 Vue 组件](#vue) · [升级 Expo 项目](#expo-upgrade) · [构建和调试 Mac 应用](#build-run-debug) · [隔离并行修改](#using-git-worktrees) · [管理 Vue 共享状态](#pinia) · [编排移动端构建流程](#eas-workflows) · [收尾开发分支](#finishing-a-development-branch) · [开发 Nuxt 网站](#nuxt) · [用证据核对完成度](#verification-before-completion) · [诊断前端构建问题](#vite) · [整理多包项目](#pnpm) · [整理页面样式规则](#unocss) · [制作交互前端原型](#web-artifacts-builder) · [为工具编写 MCP 接口](#mcp-builder) · [查阅 Claude 接口用法](#claude-api) · [记录技术选型依据](#architecture) · [准备上线前检查表](#deploy-checklist) · [维护开发文档](#documentation) · [制定测试计划](#testing-strategy) · [排序代码维护问题](#tech-debt) · [调整 Mac 窗口行为](#window-management) · [分类 Mac 项目测试失败](#test-triage)

<a id="web-design-guidelines"></a>

### 检查网页易用性

`web-design-guidelines`　按界面设计指南审查网页代码，定位键盘操作、表单标签等问题，给出文件名和行号。

**使用前请核对工具与权限**

**示例请求**

> 请审查首页和注册表单的源文件，重点检查用键盘能否完成注册、输入框有没有标签。按文件和行号列出问题，先不修改代码。

- **适用环境**　Agent Skills
- **准备**　提供网页源码，并保留技能目录内的 references/command.md。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　代码检查后，还需在浏览器里用键盘实际走一遍流程。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Vercel
- **来源**　[Vercel · vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · [上游目录](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) · [核对时的 SKILL.md（18e8440f）](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md)
- **许可**　未见明确许可　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="supabase-postgres-best-practices"></a>

### 优化 PostgreSQL 查询

`supabase-postgres-best-practices`　围绕实际表结构和查询方式，检查索引、分页及批量操作的性能。

**使用前请核对工具与权限**

**示例请求**

> 请阅读这张商品表的结构和只读查询计划，解释分页变慢的原因，给出候选索引及验证方式，不执行变更。

- **适用环境**　PostgreSQL · AI 编程助手
- **准备**　脱敏的表结构、查询或执行计划。涉及 Supabase 时核对目标项目。
- **用法**　先按上游指南加载对应技能，在测试库查看建议和查询计划，写入前复核变更。
- **检查结果**　在测试库验证查询速度和写入开销。
- **费用**　模型用量按所用客户端或 API 计费。托管数据库按所用服务方案计费。
- **作者或维护方**　Supabase
- **来源**　[Supabase · supabase/agent-skills](https://github.com/supabase/agent-skills) · [上游目录](https://github.com/supabase/agent-skills/tree/main/skills/supabase-postgres-best-practices) · [核对时的 SKILL.md（c9be0e93）](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="antfu-create-pr"></a>

### 撰写拉取请求

`antfu-create-pr`　根据当前分支的实际变更编写符合仓库约定的标题、说明和测试记录。

**使用前请核对工具与权限**

**示例请求**

> 为本次搜索优化起草一份 GitHub PR。写清改动前后差异、验证命令及尚未测试的设备，只生成草稿。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　本地 Git 工作区和相关变更记录，访问 GitHub 时确认账号权限。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　实际没跑的检查不要写成已通过。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/antfu-create-pr) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-create-pr/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-router"></a>

### 组织手机应用的页面跳转

`expo-router`　通过文件路由安排底部导航、详情页与外部深链接。

**使用前请核对工具与权限**

**示例请求**

> 给读书应用设计书架、搜索和详情页路由。列出目录结构，说明从外部链接进入时返回键该去哪。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　冷启动和应用已打开时分别验证。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-router) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-router/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vercel-react-best-practices"></a>

### 排查 React 页面卡顿

`vercel-react-best-practices`　检查 React 或 Next.js 页面，找出串行请求、重复渲染和首屏加载过多代码等性能问题。

**使用前请核对工具与权限**

**示例请求**

> 请检查商品列表页的 React 代码，找出可以并行的请求和重复渲染，按预计影响排序。只给出首项的最小修改方案与验证步骤。

- **适用环境**　Agent Skills
- **准备**　提供 React 或 Next.js 项目源码及相关依赖版本。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　在同一测试条件下比较修改前后的加载表现，再决定是否采用。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Vercel
- **来源**　[Vercel · vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · [上游目录](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) · [核对时的 SKILL.md（18e8440f）](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="supabase"></a>

### 搭建 Supabase 数据功能

`supabase`　为应用梳理数据库、对象存储与实时更新之间的连接方式。

**使用前请核对工具与权限**

**示例请求**

> 我在做一个共享书单，请先设计最小数据表和封面存储方式，说明多人同时编辑时如何刷新列表，不连接生产环境。

- **适用环境**　PostgreSQL · AI 编程助手
- **准备**　脱敏的表结构、查询或执行计划。涉及 Supabase 时核对目标项目。
- **用法**　先按上游指南加载对应技能，在测试库查看建议和查询计划，写入前复核变更。
- **检查结果**　检查数据访问范围和实时订阅的成本。
- **费用**　模型用量按所用客户端或 API 计费。托管数据库按所用服务方案计费。
- **作者或维护方**　Supabase
- **来源**　[Supabase · supabase/agent-skills](https://github.com/supabase/agent-skills) · [上游目录](https://github.com/supabase/agent-skills/tree/main/skills/supabase) · [核对时的 SKILL.md（c9be0e93）](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="antfu-issue-triage"></a>

### 整理仓库反馈

`antfu-issue-triage`　从已有问题与合并记录里找出可能重复或已经解决的反馈。

**使用前请核对工具与权限**

**示例请求**

> 只读分析这十个 Issue，列出疑似重复项、关联提交和需要追问的信息，不关闭讨论或留言。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　本地 Git 工作区和相关变更记录，访问 GitHub 时确认账号权限。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　标题相似时仍要核对复现条件。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/antfu-issue-triage) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-issue-triage/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-data-fetching"></a>

### 处理弱网和加载失败

`expo-data-fetching`　为 Expo 应用设计数据请求、缓存、重试与离线体验。

**使用前请核对工具与权限**

**示例请求**

> 为阅读列表准备首次加载、断网、缓存过期和重试四个状态，切换账号后不要显示旧数据。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　模拟断网与短时间连续重试。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-data-fetching) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-data-fetching/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vercel-composition-patterns"></a>

### 重构 React 组件接口

`vercel-composition-patterns`　用组合方式替代不断增加的开关参数，拆分组件中的可变部分。

**使用前请核对工具与权限**

**示例请求**

> 这个卡片组件有七个布尔开关。请保留现有行为，展示如何用组合组件覆盖三种常用布局。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　React 项目、依赖版本和需要检查的组件代码。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　明确旧接口如何迁移及何时移除。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Vercel
- **来源**　[Vercel · vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · [上游目录](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) · [核对时的 SKILL.md（18e8440f）](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/composition-patterns/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="antfu-simplify"></a>

### 精简代码变更

`antfu-simplify`　按改动块判断必要性，找出可以撤去又不影响目标行为的部分。

**使用前请核对工具与权限**

**示例请求**

> 从本次修复里找出与故障无关的重构和格式变动，给出保留理由与精简建议，暂不改代码。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　本地 Git 工作区和相关变更记录，访问 GitHub 时确认账号权限。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　精简前后应满足相同测试。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/antfu-simplify) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-simplify/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-design-system"></a>

### 统一移动端主题

`expo-design-system`　用可复用的颜色、间距和字体规则统一多个页面。

**使用前请核对工具与权限**

**示例请求**

> 这三个页面的按钮各有一套样式。先整理公共规则，再给出浅色、深色和大字号下的对照例子。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　检查系统字号调大后的布局。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-design-system) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-design-system/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="webapp-testing"></a>

### 测试本地网页

`webapp-testing`　用 Playwright 打开本地网页，模拟点击和输入，检查界面状态、浏览器日志并保存可复查的截图。

**使用前请核对工具与权限**

**示例请求**

> 打开本地的技能库网页，搜索 Excel，收藏一个结果后刷新，确认收藏仍然存在。分别用桌面和手机宽度测试，报告实际看到的结果。

- **适用环境**　Claude Code
- **准备**　需本地页面、Python、Playwright 及对应的浏览器。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　用测试数据运行，避免触发真实提交。单独核对没有结果时的界面。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="systematic-debugging"></a>

### 定位故障根因

`systematic-debugging`　复现异常，收集证据并逐个验证假设，找到导致问题的最小条件。

**使用前请核对工具与权限**

**示例请求**

> 搜索框清空后结果没恢复。请从可复现步骤开始排查，给出状态变化、根因和一个能防止复发的测试。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　修复前先证明原问题能稳定出现。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vercel-react-native-skills"></a>

### 优化移动端列表

`vercel-react-native-skills`　检查 React Native 和 Expo 列表渲染、图片加载及滚动体验。

**使用前请核对工具与权限**

**示例请求**

> 检查长商品列表滚动卡顿的原因，优先找无效重绘和大图开销，给出可测量的优化方案。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　React 项目、依赖版本和需要检查的组件代码。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　在真实设备上比较前后表现。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Vercel
- **来源**　[Vercel · vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · [上游目录](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-native-skills) · [核对时的 SKILL.md（18e8440f）](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-native-skills/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="antfu-upgrade-deps"></a>

### 规划依赖升级

`antfu-upgrade-deps`　按更新幅度和迁移说明整理前端依赖，识别需要手动适配的版本。

**使用前请核对工具与权限**

**示例请求**

> 检查项目中 Vite 相关依赖，列出不能直接跨大版本升级的包、迁移依据和分批验证顺序。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　本地 Git 工作区和相关变更记录，访问 GitHub 时确认账号权限。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　先比较运行环境要求和插件兼容性。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/antfu-upgrade-deps) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/antfu-upgrade-deps/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-native-ui"></a>

### 设计原生应用界面

`expo-native-ui`　针对手机系统习惯安排原生控件、列表样式与页面层次。

**使用前请核对工具与权限**

**示例请求**

> 按现有主题做一个书签管理页，包含搜索、收藏、空状态和撤销操作，兼顾小屏幕。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　检查键盘弹出、手势返回和安全区域。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-native-ui) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-native-ui/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="test-driven-development"></a>

### 先写失败测试

`test-driven-development`　先用一个失败用例描述正确行为，再实现最小改动并复查。

**使用前请核对工具与权限**

**示例请求**

> 为金额汇总增加空值处理。先写一条会失败的测试，验证空值与零不同，再实现并跑全部相关用例。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　失败应由目标问题造成，不能只是环境错误。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/test-driven-development) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vercel-react-view-transitions"></a>

### 为 React 页面加过渡

`vercel-react-view-transitions`　利用视图过渡为列表到详情页提供连贯的视觉变化。

**使用前请核对工具与权限**

**示例请求**

> 让相册卡片点开后平滑过渡到详情，保留返回路径。用户偏好减少动态效果时直接切换。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　React 项目、依赖版本和需要检查的组件代码。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　核对版本支持以及不支持时的回退体验。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Vercel
- **来源**　[Vercel · vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) · [上游目录](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-view-transitions) · [核对时的 SKILL.md（18e8440f）](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-view-transitions/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vitepress"></a>

### 搭建项目文档站

`vitepress`　用 Markdown 组织入门页、指南和侧边栏，生成静态文档网站。

**使用前请核对工具与权限**

**示例请求**

> 帮我把现有的安装、示例和故障排查三份文档做成 VitePress 站点，保留原文档并检查内部链接。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　部署到子路径时检查图片和资源地址。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/vitepress) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitepress/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-animation"></a>

### 设计手机操作反馈

`expo-animation`　根据交互目的安排列表切换、拖动及状态变化的动画。

**使用前请核对工具与权限**

**示例请求**

> 给排序功能设计一段拖动反馈，明确取消手势和减少动态效果两种情况，提供最小示例。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　快速连续操作时不能跳到错误位置。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-animation) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-animation/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="receiving-code-review"></a>

### 逐条核对评审建议

`receiving-code-review`　把含糊的代码评审意见拆成可验证的断言，区分需要改动与需要澄清的部分。

**使用前请核对工具与权限**

**示例请求**

> 请逐条检查这三条评审意见，对照当前代码给出证据和处理建议。对相互冲突的意见先提问。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　每项决定都应能追溯到原评论。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/receiving-code-review) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/receiving-code-review/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vitest"></a>

### 编写前端单元测试

`vitest`　为 TypeScript 或 JavaScript 逻辑准备独立测试、模拟数据和边界条件。

**使用前请核对工具与权限**

**示例请求**

> 给技能搜索函数补充大小写、中文、多关键词和空查询四个测试，用固定的小数组验证结果。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　逐个测试和整套测试都应可重复运行。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/vitest) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vitest/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-web-to-native"></a>

### 将网页迁移到移动端

`expo-web-to-native`　梳理 React 网站能复用的逻辑和需要换成原生界面的部分。

**使用前请核对工具与权限**

**示例请求**

> 评估把现有 React 阅读站迁移为手机应用的成本，列出能保留的模块、需替换的浏览器接口和首个试点页。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　检查本地文件、存储和登录是否依赖浏览器。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-web-to-native) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-web-to-native/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="frontend-testing-debugging"></a>

### 排查网页交互和布局问题

`frontend-testing-debugging`　在浏览器里重现页面错位或按钮失灵的问题，检查控制台报错，做小范围修复后再走一遍原流程。

**使用前请核对工具与权限**

**示例请求**

> 请打开本地预览页，在手机和桌面宽度下测试分类菜单。复现选中后菜单遮住搜索栏的问题，修复并重新测试，附上前后截图。

- **适用环境**　Codex · Build Web Apps
- **准备**　需能运行项目，并可使用 Browser 插件或 Playwright。
- **用法**　在 Codex 的插件目录查找 Build Web Apps，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　记录复现步骤。改完重新加载页面，确认原操作和相邻功能都能正常使用。
- **费用**　需核对 Codex 账户和插件的使用条件。本条未核实模型额度及本地开发环境成本。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-apps/skills/frontend-testing-debugging) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-apps/skills/frontend-testing-debugging/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="requesting-code-review"></a>

### 准备代码评审

`requesting-code-review`　整理需求、改动范围和提交区间，让评审者聚焦真正有风险的部分。

**使用前请核对工具与权限**

**示例请求**

> 为本次收藏功能写一份评审请求，注明基准提交、预期行为、已跑测试和仍需复核的兼容性问题。只起草。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　核对提交范围是否包含所有相关改动。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/requesting-code-review) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vue"></a>

### 制作 Vue 组件

`vue`　用 Vue 的组合式接口组织属性、事件和响应式状态。

**使用前请核对工具与权限**

**示例请求**

> 把收藏按钮改成 Vue 3 组件，支持选中、禁用和键盘触发，给父组件一个可运行的使用示例。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　检查快速点击时状态是否一致。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/vue) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vue/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="expo-upgrade"></a>

### 升级 Expo 项目

`expo-upgrade`　按 SDK 版本核对原生依赖与配置，减少升级后的运行问题。

**使用前请核对工具与权限**

**示例请求**

> 检查项目的 Expo SDK 和插件版本，列出每一步的依赖变化、回滚点和 iOS 与 Android 验证项。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　原生依赖变化后应重新构建验证。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/expo-upgrade) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/expo-upgrade/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="build-run-debug"></a>

### 构建和调试 Mac 应用

`build-run-debug`　识别 Mac 应用的工程类型，配置可重复使用的构建和启动脚本，结合运行日志排查启动失败。

**使用前请核对工具与权限**

**示例请求**

> 请检查这个 SwiftUI 项目为什么编译成功却打不开窗口。先确认可运行的目标，再配置构建脚本，启动应用并用日志解释问题。

- **适用环境**　Codex · Build macOS Apps
- **准备**　需使用 Mac，并安装与项目匹配的 Xcode 或 Swift 工具链。
- **用法**　在 Codex 的插件目录查找 Build macOS Apps，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　脚本会停止原有应用进程再启动新版。先确认目标进程，并保存旧窗口中的工作。
- **费用**　需核对 Codex 账户和插件的使用条件。本条未核实模型额度及本地开发环境成本。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-macos-apps/skills/build-run-debug) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-macos-apps/skills/build-run-debug/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="using-git-worktrees"></a>

### 隔离并行修改

`using-git-worktrees`　利用 Git 工作树为独立分支准备工作目录，避免相互覆盖。

**使用前请核对工具与权限**

**示例请求**

> 我想同时修首页和写文档。先列出现有工作树，设计互不冲突的目录与分支名，暂不创建。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　保留未提交修改，防止目录被意外加入仓库。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="pinia"></a>

### 管理 Vue 共享状态

`pinia`　让多个页面一致读取和更新收藏、筛选或购物车状态。

**使用前请核对工具与权限**

**示例请求**

> 把收藏列表提取成 Pinia store，避免重复 ID。演示详情页取消收藏后列表如何同步。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　区分本次浏览状态与需要持久保存的数据。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/pinia) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/pinia/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="eas-workflows"></a>

### 编排移动端构建流程

`eas-workflows`　用 EAS 的 YAML 工作流安排检查、构建和预览任务。

**使用前请核对工具与权限**

**示例请求**

> 写一份仅针对测试分支的工作流草案，先检查再生成预览，不提交商店。标出用量和权限要求。

- **适用环境**　Expo · AI 编程助手
- **准备**　Expo 项目、SDK 版本、目标系统和适用的本地预览环境。远程运行需 EAS 项目权限。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　确认不会触发生产发布或超出预算。
- **费用**　模型用量按所用客户端或 API 计费。如使用远程构建，需核对 EAS 方案与配额。
- **作者或维护方**　Expo
- **来源**　[Expo · expo/skills](https://github.com/expo/skills) · [上游目录](https://github.com/expo/skills/tree/main/plugins/expo/skills/eas-workflows) · [核对时的 SKILL.md（759923e0）](https://github.com/expo/skills/blob/759923e0f388dbdab41d014a47fbf87a74bf6621/plugins/expo/skills/eas-workflows/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="finishing-a-development-branch"></a>

### 收尾开发分支

`finishing-a-development-branch`　在合并之前核对测试和工作区状态，列出合并、提审或保留分支的选择。

**使用前请核对工具与权限**

**示例请求**

> 请检查这条功能分支能否交付，列出尚未通过的测试和合并前需要决定的事项。不要删除分支或推送。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　确认哪些提交还没有进入目标分支。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/finishing-a-development-branch) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="nuxt"></a>

### 开发 Nuxt 网站

`nuxt`　整理文件路由、数据加载与渲染方式，适合内容型网站。

**使用前请核对工具与权限**

**示例请求**

> 为开源技能库设计 Nuxt 分类页和详情页，使用本地 JSON。列出静态生成时每个页面的路径。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　直接刷新详情网址应能加载内容。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/nuxt) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/nuxt/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="verification-before-completion"></a>

### 用证据核对完成度

`verification-before-completion`　把完成声明对应到刚运行的检查结果，找出没有覆盖的行为。

**使用前请核对工具与权限**

**示例请求**

> 交付前重新验证导入和导出。逐项写出使用的数据、运行结果和未测的场景，失败时保留报错。

- **适用环境**　Superpowers · AI 编程助手
- **准备**　明确任务目标、现有约束和可复现样例。涉及代码时提供项目副本。
- **用法**　根据仓库中对应客户端的指南启用 Superpowers，明确本次任务和可以修改的范围。
- **检查结果**　不要把上一次运行的结果当作本次证据。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Superpowers · obra
- **来源**　[Superpowers · obra · obra/superpowers](https://github.com/obra/superpowers) · [上游目录](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) · [核对时的 SKILL.md（522986da）](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="vite"></a>

### 诊断前端构建问题

`vite`　检查 Vite 项目配置、资源路径和开发环境与构建产物的差异。

**使用前请核对工具与权限**

**示例请求**

> 开发时图片正常，放到 GitHub Pages 子目录就丢失。请定位配置问题，给出最小修改和验证方式。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　使用构建产物复查路径。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/vite) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/vite/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="pnpm"></a>

### 整理多包项目

`pnpm`　检查 pnpm 工作区配置、依赖范围和锁文件，帮助复现安装环境。

**使用前请核对工具与权限**

**示例请求**

> 这个仓库有网站和工具包两个子项目，请检查工作区边界，列出只运行网站测试的命令和依赖来源。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　区分根目录和子项目声明的依赖。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/pnpm) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/pnpm/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="unocss"></a>

### 整理页面样式规则

`unocss`　用原子样式和复用规则统一界面的间距、文字和响应式布局。

**使用前请核对工具与权限**

**示例请求**

> 把重复出现的卡片样式提炼成 UnoCSS 快捷规则，保留悬停和焦点外观，并给出迁移示例。

- **适用环境**　可读取项目文件的 AI 编程助手
- **准备**　提供项目相关文件、依赖版本及可复现的小例子。
- **用法**　按仓库说明选用单项技能，核对项目所用版本。提交或远程操作前先检查差异。
- **检查结果**　检查生产构建是否移除了动态类名。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthony Fu
- **来源**　[Anthony Fu · antfu/skills](https://github.com/antfu/skills) · [上游目录](https://github.com/antfu/skills/tree/main/skills/unocss) · [核对时的 SKILL.md（33347c73）](https://github.com/antfu/skills/blob/33347c73b1227a4e15ee653fc4d617ac2e820b86/skills/unocss/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="web-artifacts-builder"></a>

### 制作交互前端原型

`web-artifacts-builder`　把多控件、多状态的需求做成可交互的网页示例。

**使用前请核对工具与权限**

**示例请求**

> 做一个不联网的展览预约原型，使用虚构场次，能筛选、选择日期、清空选择和预览摘要。

- **适用环境**　Claude Code
- **准备**　交互需求、Node.js 和可运行构建脚本的独立项目目录。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　用一遍空数据、满员和反复点击的流程。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/web-artifacts-builder/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="mcp-builder"></a>

### 为工具编写 MCP 接口

`mcp-builder`　按工具调用场景组织接口、参数、返回值和测试样例。

**使用前请核对工具与权限**

**示例请求**

> 为本地公开书目样本设计只读 MCP 查询工具，只支持按作者和标题查找。给参数示例、错误情况和测试用例。

- **适用环境**　Claude Code
- **准备**　目标服务的接口文档、开发环境与隔离的测试数据。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　只开放预期的数据与操作范围。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/mcp-builder/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="claude-api"></a>

### 查阅 Claude 接口用法

`claude-api`　根据所用语言和 SDK 版本查找 Claude API 的调用范例与配置说明。

**使用前请核对工具与权限**

**示例请求**

> 检查这段 Python 示例的参数是否符合当前 SDK，给出一次最小请求和错误处理思路，不读取密钥或发起调用。

- **适用环境**　Claude Code
- **准备**　SDK 项目与版本信息，实际调用需要可用的 API 访问权限。
- **用法**　按上游说明在客户端启用该目录，先用项目副本试跑，核对修改后再合并。
- **检查结果**　对照官方版本确认参数、可用模型和计费。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/claude-api) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/claude-api/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="architecture"></a>

### 记录技术选型依据

`architecture`　比较技术方案、约束与代价，将决定和备选方案写成架构决策记录。

**使用前请核对工具与权限**

**示例请求**

> 为本地搜索和服务端搜索写一份选择说明，考虑离线使用、更新频率与维护人力，列出重新评估的条件。

- **适用环境**　Claude Cowork · engineering
- **准备**　项目背景、代码或技术记录，先去除日志中的敏感信息。
- **用法**　从上游找到 engineering 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　假设的访问量不能写成实际数据。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering/skills/architecture) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/architecture/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="deploy-checklist"></a>

### 准备上线前检查表

`deploy-checklist`　从变更内容推导发布前要检查的配置、观测点与回退条件。

**使用前请核对工具与权限**

**示例请求**

> 给静态技能库首次上线做检查表，覆盖子目录路径、缓存、移动端和错误页。仅起草，不部署。

- **适用环境**　Claude Cowork · engineering
- **准备**　项目背景、代码或技术记录，先去除日志中的敏感信息。
- **用法**　从上游找到 engineering 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查是否具备恢复上一版的材料。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering/skills/deploy-checklist) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/deploy-checklist/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="documentation"></a>

### 维护开发文档

`documentation`　根据实际接口、项目结构和变更记录补写技术说明。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 检查示例代码和 README 中的安装说明是否一致。列出缺少的环境变量名与最小示例，不展示变量值。

- **适用环境**　Claude Cowork · engineering
- **准备**　项目背景、代码或技术记录，先去除日志中的敏感信息。
- **用法**　从上游找到 engineering 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　在干净环境复查命令顺序。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering/skills/documentation) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/documentation/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="testing-strategy"></a>

### 制定测试计划

`testing-strategy`　根据用户影响排列单元测试、集成测试和端到端检查的次序。

**使用前请核对工具与权限**

**示例请求**

> 请为导出收藏清单设计测试计划，覆盖空列表、特殊字符、重复项和离线模式，标出哪些用例最值得自动化。

- **适用环境**　Claude Cowork · engineering
- **准备**　项目背景、代码或技术记录，先去除日志中的敏感信息。
- **用法**　从上游找到 engineering 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　每个测试都要有可观察的预期结果。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering/skills/testing-strategy) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/testing-strategy/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="tech-debt"></a>

### 排序代码维护问题

`tech-debt`　识别重复逻辑、脆弱依赖和缺少测试的地方，按影响安排改进。

**使用前请核对工具与权限**

**示例请求**

> 评估当前网站维护起来最费时的三处代码，附文件位置、原因和一个最小可验证的改善方案。

- **适用环境**　Claude Cowork · engineering
- **准备**　项目背景、代码或技术记录，先去除日志中的敏感信息。
- **用法**　从上游找到 engineering 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　不要只按代码行数判断维护难度。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering/skills/tech-debt) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/engineering/skills/tech-debt/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="window-management"></a>

### 调整 Mac 窗口行为

`window-management`　配置 SwiftUI 窗口尺寸、恢复状态和多窗口切换方式。

**使用前请核对工具与权限**

**示例请求**

> 检查这个 macOS 应用为什么每次打开都恢复到过窄的窗口。说明默认宽度、最小尺寸与恢复状态的关系。

- **适用环境**　Codex · Build macOS Apps
- **准备**　Mac、Xcode、可复现问题的本地工程以及对应的构建或测试日志。
- **用法**　查看 Build macOS Apps 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　在不同分辨率和重新启动后复测。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-macos-apps/skills/window-management) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-macos-apps/skills/window-management/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)

<a id="test-triage"></a>

### 分类 Mac 项目测试失败

`test-triage`　从 Xcode 或 SwiftPM 的结果中定位最早出错的测试和需要复现的环境。

**使用前请核对工具与权限**

**示例请求**

> 分析这份测试日志，区分编译、环境和断言失败。优先给出可以单独重跑的最小用例和复查命令。

- **适用环境**　Codex · Build macOS Apps
- **准备**　Mac、Xcode、可复现问题的本地工程以及对应的构建或测试日志。
- **用法**　查看 Build macOS Apps 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　不要把后续连锁失败当成多个根因。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-macos-apps/skills/test-triage) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-macos-apps/skills/test-triage/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回开发测试](#cat-dev) · [返回首页](../README.md)
