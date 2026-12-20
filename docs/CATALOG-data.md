# 数据分析 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 33 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[数据分析](#cat-data)

<a id="cat-data"></a>

## 数据分析

[检查表格里的异常数据](#explore-data) · [预览大型数据文件](#read-file) · [对比两版表格](#recipe-compare-sheet-tabs) · [转换表格和数据格式](#convert-file) · [把笔记变成可筛选的表格](#obsidian-bases) · [用自然语言查本地表格](#query) · [制作交互数据看板](#build-dashboard) · [计算地理距离与范围](#spatial) · [复核分析结论](#validate-data) · [检索 DuckDB 用法](#duckdb-docs) · [用 Python 制作图表](#create-viz) · [了解已有数据库结构](#attach-db) · [检查 Google 表格公式](#google-sheets) · [汇总问卷结果](#recipe-collect-form-responses) · [设计 A/B 对照实验](#ab-testing) · [把在线表导出为 CSV](#recipe-backup-sheet-as-csv) · [按数据库方言编写 SQL](#sql-queries) · [设计产品使用指标](#analytics) · [解释数据波动](#statistical-analysis) · [区分不同渠道的贡献](#attribution) · [整理营销效果报告](#performance-report) · [复盘产品指标](#metrics-review) · [定义关键指标口径](#design-kpis) · [追查指标异常](#metric-diagnostics) · [整理分析笔记本](#jupyter-notebooks) · [制作月度指标简报](#kpi-reporting) · [制作项目甘特图](#gantt-chart-visualization) · [将统计数据画在地图上](#geospatial-and-cartographic-visualization) · [改善图表可读性](#accessibility-and-inclusive-visualization) · [优化关系图布局](#node-link-and-diagram-layout) · [显示估计值的不确定性](#statistical-and-uncertainty-visualization) · [核对图表与原始数据](#testing-data-visualizations) · [排版含图表的报告](#reports-pdfs-and-slide-automation)

<a id="explore-data"></a>

### 检查表格里的异常数据

`explore-data`　接手一张陌生表格时，先找缺失值、重复编号和异常金额，弄清每行代表什么，再决定怎么汇总。

**使用前请核对工具与权限**

**示例请求**

> 检查附件中的报名表。统计各字段的空值，标出重复报名号和负数金额，把恢复统计口径前要问的问题列出来。保留原表，不自动删除记录。

- **适用环境**　Claude Cowork · data
- **准备**　提供 CSV 或 Excel 文件。分析数据库时，需只读访问相应的数据表。
- **用法**　在 Claude 的插件目录中查找 data，先检查插件内容和连接权限。也可以从来源仓库阅读整个插件的安装说明。
- **检查结果**　编号重复可能代表一人多次报名。先弄清业务规则，再决定要不要合并。
- **费用**　核对 Claude 方案与用量。外部数据服务可能另行收费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/explore-data) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/explore-data/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[查看练习](CASES.md) · [使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="read-file"></a>

### 预览大型数据文件

`read-file`　通过 DuckDB 查看 CSV、Parquet 或 Excel 的列类型和少量样本，判断数据能否使用。

**使用前请核对工具与权限**

**示例请求**

> 不要整表导出。先看这批记录的字段、行数和五行去标识样本，标出可能被识别为数字的编号列。

- **适用环境**　DuckDB · Claude Code
- **准备**　可用的 DuckDB 环境、脱敏的本地数据或只读数据库。
- **用法**　按上游安装说明启用 DuckDB 插件，先用小样本检查字段类型、返回行数和输出目录。
- **检查结果**　比较推断出的字段类型和原始样本。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　DuckDB
- **来源**　[DuckDB · duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) · [上游目录](https://github.com/duckdb/duckdb-skills/tree/main/skills/read-file) · [核对时的 SKILL.md（44dfbbb4）](https://github.com/duckdb/duckdb-skills/blob/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/read-file/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="recipe-compare-sheet-tabs"></a>

### 对比两版表格

`recipe-compare-sheet-tabs`　按照共同编号比对两个标签页，找出新增、缺失和被修改的行。

**使用前请核对工具与权限**

**示例请求**

> 将新旧库存按货号对齐，列出增减项、数量变化和重复货号。行序变化不算内容修改。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　不要按相同行号直接相减。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-compare-sheet-tabs) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-compare-sheet-tabs/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="convert-file"></a>

### 转换表格和数据格式

`convert-file`　在 CSV、Parquet、JSON 和 Excel 之间转换，保留原始数据供比对。

**使用前请核对工具与权限**

**示例请求**

> 把订单 CSV 另存为 Parquet，订单编号按文本处理。比对转换前后的行数、空值数和日期范围。

- **适用环境**　DuckDB · Claude Code
- **准备**　可用的 DuckDB 环境、脱敏的本地数据或只读数据库。
- **用法**　按上游安装说明启用 DuckDB 插件，先用小样本检查字段类型、返回行数和输出目录。
- **检查结果**　检查前导零、日期精度及换行符。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　DuckDB
- **来源**　[DuckDB · duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) · [上游目录](https://github.com/duckdb/duckdb-skills/tree/main/skills/convert-file) · [核对时的 SKILL.md（44dfbbb4）](https://github.com/duckdb/duckdb-skills/blob/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/convert-file/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="obsidian-bases"></a>

### 把笔记变成可筛选的表格

`obsidian-bases`　为 Obsidian 笔记生成表格和卡片视图，按属性筛选、排序，随时查看阅读或项目进度。

**使用前请核对工具与权限**

**示例请求**

> 为「书单」文件夹创建一个 .base 文件。表格列出书名、作者和阅读状态，再建一个只显示「在读」书籍的卡片视图，保留原笔记。

- **适用环境**　Agent Skills · Obsidian
- **准备**　笔记属性样例，并在 Obsidian 中启用 Bases 核心插件。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　先对照几篇原笔记检查属性名，避免筛选时漏掉记录。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Obsidian
- **来源**　[Obsidian · obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · [上游目录](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases) · [核对时的 SKILL.md（43d0e1fa）](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/obsidian-bases/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="query"></a>

### 用自然语言查本地表格

`query`　直接对文件或已连接的 DuckDB 数据表提出问题，并获得可重现的查询。

**使用前请核对工具与权限**

**示例请求**

> 按渠道统计每周报名人数。给出可复查的只读 SQL，说明同一个人多次报名时采用的统计口径。

- **适用环境**　DuckDB · Claude Code
- **准备**　可用的 DuckDB 环境、脱敏的本地数据或只读数据库。
- **用法**　按上游安装说明启用 DuckDB 插件，先用小样本检查字段类型、返回行数和输出目录。
- **检查结果**　分别列出原始行数和去重人数。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　DuckDB
- **来源**　[DuckDB · duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) · [上游目录](https://github.com/duckdb/duckdb-skills/tree/main/skills/query) · [核对时的 SKILL.md（44dfbbb4）](https://github.com/duckdb/duckdb-skills/blob/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/query/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="build-dashboard"></a>

### 制作交互数据看板

`build-dashboard`　把表格整理成可在浏览器查看的报告，支持按日期、渠道等条件筛选，并联动更新图表与明细。

**使用前请核对工具与权限**

**示例请求**

> 用活动报名表做一页 HTML 看板。能按来源和月份筛选，同时更新报名数、到场率及趋势图。只保留汇总数据，并说明打开时是否需要联网。

- **适用环境**　Claude Cowork · data
- **准备**　需有权使用的数据、HTML 运行环境，部分图表依赖外部资源。
- **用法**　在 Claude 的插件目录中查找 data，先检查插件内容和连接权限。也可以从来源仓库阅读整个插件的安装说明。
- **检查结果**　检查筛选后的合计值和空数据状态。分享前检查文件里是否嵌入了个人信息。
- **费用**　核对 Claude 方案与用量。外部数据服务可能另行收费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/build-dashboard) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/build-dashboard/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="spatial"></a>

### 计算地理距离与范围

`spatial`　用位置、距离和区域关系分析门店、站点或城市设施的分布。

**使用前请核对工具与权限**

**示例请求**

> 用公开站点和公园坐标找出每个公园最近的车站，标出距离超过 1 千米的公园。说明使用的距离定义。

- **适用环境**　DuckDB · Claude Code
- **准备**　可用的 DuckDB 环境、脱敏的本地数据或只读数据库。
- **用法**　按上游安装说明启用 DuckDB 插件，先用小样本检查字段类型、返回行数和输出目录。
- **检查结果**　检查经纬度顺序及结果单位。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　DuckDB
- **来源**　[DuckDB · duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) · [上游目录](https://github.com/duckdb/duckdb-skills/tree/main/skills/spatial) · [核对时的 SKILL.md（44dfbbb4）](https://github.com/duckdb/duckdb-skills/blob/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/spatial/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="validate-data"></a>

### 复核分析结论

`validate-data`　从报告中的一句结论反查计算过程，检查分母、样本范围、关联重复和时间口径，标出证据缺口。

**使用前请核对工具与权限**

**示例请求**

> 核查报告里「完课率提升 12%」的结论，按原始明细重算两期完课率。列出分子、分母、排除条件，区分相对增幅和百分点。

- **适用环境**　Claude Cowork · data
- **准备**　提供原始数据或只读查询结果、统计定义与报告草稿。
- **用法**　在 Claude 的插件目录中查找 data，先检查插件内容和连接权限。也可以从来源仓库阅读整个插件的安装说明。
- **检查结果**　反查几条被剔除的记录。样本不同时，不直接把变化归因于活动。
- **费用**　核对 Claude 方案与用量。外部数据服务可能另行收费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/validate-data) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/validate-data/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="duckdb-docs"></a>

### 检索 DuckDB 用法

`duckdb-docs`　从本地缓存的 DuckDB 文档与博客索引里查找语法示例。

**使用前请核对工具与权限**

**示例请求**

> 查找 DuckDB 批量读取不同列名 CSV 的文档，给出最短的示例及文档链接，注明哪些版本适用。

- **适用环境**　DuckDB · Claude Code
- **准备**　可用的 DuckDB 环境、脱敏的本地数据或只读数据库。
- **用法**　按上游安装说明启用 DuckDB 插件，先用小样本检查字段类型、返回行数和输出目录。
- **检查结果**　缓存版本要与本机版本对得上。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　DuckDB
- **来源**　[DuckDB · duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) · [上游目录](https://github.com/duckdb/duckdb-skills/tree/main/skills/duckdb-docs) · [核对时的 SKILL.md（44dfbbb4）](https://github.com/duckdb/duckdb-skills/blob/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/duckdb-docs/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="create-viz"></a>

### 用 Python 制作图表

`create-viz`　根据要回答的问题选择图形，处理刻度、标注和单位，为报告输出静态图，或制作可以悬停查看的交互图。

**使用前请核对工具与权限**

**示例请求**

> 用附件的每周报名数据画一张趋势图，标出活动上线日，缺失周留空。输出带中文标签的 PNG 和可复现的 Python 脚本。

- **适用环境**　Claude Cowork · data
- **准备**　需 Python 和合适的绘图库，中文标签需可用的中文字体。
- **用法**　在 Claude 的插件目录中查找 data，先检查插件内容和连接权限。也可以从来源仓库阅读整个插件的安装说明。
- **检查结果**　核对坐标轴、单位和日期间隔。不要把缺失的周当作零。
- **费用**　核对 Claude 方案与用量。外部数据服务可能另行收费。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/create-viz) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/create-viz/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="attach-db"></a>

### 了解已有数据库结构

`attach-db`　接入本地 DuckDB 文件，列举表、列和记录数量，为后续查询准备环境。

**使用前请核对工具与权限**

**示例请求**

> 只读检查我提供的样例数据库，列出表名、字段和行数。说明会留下哪些会话状态文件，先不改业务数据。

- **适用环境**　DuckDB · Claude Code
- **准备**　可用的 DuckDB 环境、脱敏的本地数据或只读数据库。
- **用法**　按上游安装说明启用 DuckDB 插件，先用小样本检查字段类型、返回行数和输出目录。
- **检查结果**　确认使用的是样例数据库和正确的路径。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　DuckDB
- **来源**　[DuckDB · duckdb/duckdb-skills](https://github.com/duckdb/duckdb-skills) · [上游目录](https://github.com/duckdb/duckdb-skills/tree/main/skills/attach-db) · [核对时的 SKILL.md（44dfbbb4）](https://github.com/duckdb/duckdb-skills/blob/44dfbbb414e54187964a2212eae28495f6ae21d9/skills/attach-db/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="google-sheets"></a>

### 检查 Google 表格公式

`google-sheets`　定位 Google 表格中的工作表和单元格范围，排查重复数据、异常公式或图表引用错误。

**使用前请核对工具与权限**

**示例请求**

> 请检查我提供的 Google 表格中「订单」页的 A1:H500，列出重复订单号和金额公式异常的行号，给出修复建议，保留原表不变。

- **适用环境**　Codex · Google Drive
- **准备**　需连接 Google Drive 且能读取目标表格，直接修改还需编辑权限。
- **用法**　在 Codex 的插件目录查找 Google Drive，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　先核对工作表名称和单元格范围。以原表为模板时，先复制再改，避免覆盖数据。
- **费用**　需核对 Codex 账户和插件的使用条件。还需相应服务账号，功能和费用取决于服务方案。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/google-drive/skills/google-sheets) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/google-drive/skills/google-sheets/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="recipe-collect-form-responses"></a>

### 汇总问卷结果

`recipe-collect-form-responses`　提取 Google 表单回复，汇总选项分布并整理匿名反馈。

**使用前请核对工具与权限**

**示例请求**

> 对培训反馈做一次只读汇总，单选题给比例，多选题给人数，自由文本去掉姓名后提炼共性问题。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　多选题的占比合计可能超过百分之百。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-collect-form-responses) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-collect-form-responses/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="ab-testing"></a>

### 设计 A/B 对照实验

`ab-testing`　确定要验证的假设、主要指标和停止规则，减少凭感觉判断输赢。

**使用前请核对工具与权限**

**示例请求**

> 设计一次下载按钮文案测试，主指标用成功找到安装包的比例。先列缺失的数据，不假设已有足够的样本。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。补充匿名指标、时间范围及统计口径。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　检查分组单位、重复访问与提前停止问题。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ab-testing) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/ab-testing/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="recipe-backup-sheet-as-csv"></a>

### 把在线表导出为 CSV

`recipe-backup-sheet-as-csv`　将指定工作表的内容导出为本地文件，供备份和后续处理。

**使用前请核对工具与权限**

**示例请求**

> 把测试表中的「报名」页导出为 UTF-8 CSV，保持编号前导零，检查中文和带逗号的单元格。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　CSV 不保留工作簿格式与多页结构。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-backup-sheet-as-csv) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-backup-sheet-as-csv/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="sql-queries"></a>

### 按数据库方言编写 SQL

`sql-queries`　围绕已知表结构编写可解释的查询，处理分组和多表关联。

**使用前请核对工具与权限**

**示例请求**

> 用提供的两张表按自然周统计新用户和复访人数，适配 PostgreSQL。只写 SELECT，并解释去重和时区处理。

- **适用环境**　Claude Cowork · data
- **准备**　字段字典、脱敏数据样本和业务口径。连接数据库时优先用只读权限。
- **用法**　从上游找到 data 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查多表关联是否放大行数。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/sql-queries) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/sql-queries/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="analytics"></a>

### 设计产品使用指标

`analytics`　把一个真实问题拆成可观察的事件、属性与计算方法。

**使用前请核对工具与权限**

**示例请求**

> 想知道新手为什么找不到安装包。请定义最少的测量事件和指标分母，不采集仓库地址、文件名或用户身份。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。补充匿名指标、时间范围及统计口径。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　同一操作不能被重复上报。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/analytics) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/analytics/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="statistical-analysis"></a>

### 解释数据波动

`statistical-analysis`　从分布、离群点和样本量入手判断差异是否值得继续调查。

**使用前请核对工具与权限**

**示例请求**

> 比较两期活动的到场时长，给出中位数、四分位数和极端值，说明样本量会如何影响解读。

- **适用环境**　Claude Cowork · data
- **准备**　字段字典、脱敏数据样本和业务口径。连接数据库时优先用只读权限。
- **用法**　从上游找到 data 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　不要把相关性直接写成因果关系。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/data/skills/statistical-analysis) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/data/skills/statistical-analysis/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="attribution"></a>

### 区分不同渠道的贡献

`attribution`　比较首次接触和最后一次访问等归因方式，解释为何同一结果有不同来源。

**使用前请核对工具与权限**

**示例请求**

> 用提供的虚构路径表，分别按首次和最后一次来源统计下载数，解释差距，保留未知来源。

- **适用环境**　支持 Agent Skills 的助手
- **准备**　产品介绍、受众、营销目标和可引用的真实材料。补充匿名指标、时间范围及统计口径。
- **用法**　按仓库说明载入相应技能，先填产品和市场背景，要求助手把缺失信息标成待补充。
- **检查结果**　归因分配不能单独证明因果关系。
- **费用**　模型用量按所用客户端或 API 计费。外部分析与投放工具按所选服务收费。
- **作者或维护方**　Corey Haines
- **来源**　[Corey Haines · coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) · [上游目录](https://github.com/coreyhaines31/marketingskills/tree/main/skills/attribution) · [核对时的 SKILL.md（90606af7）](https://github.com/coreyhaines31/marketingskills/blob/90606af73c0848bc7d86e011a2e305c83961e0b3/skills/attribution/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="performance-report"></a>

### 整理营销效果报告

`performance-report`　将活动支出、转化和渠道表现按相同统计口径放进一份报告。

**使用前请核对工具与权限**

**示例请求**

> 把本月三个渠道的汇总数据做成一页效果报告，列出投入、有效报名和口径差异，标记无法直接比较的部分。

- **适用环境**　Claude Cowork · marketing
- **准备**　产品背景、受众、品牌规则与可核实的文案或表现数据。
- **用法**　从上游找到 marketing 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　核对分母、渠道重复和时间范围。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/marketing/skills/performance-report) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/marketing/skills/performance-report/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="metrics-review"></a>

### 复盘产品指标

`metrics-review`　对照目标值与历史数据找出异常变化，写出下一步待验证的问题。

**使用前请核对工具与权限**

**示例请求**

> 阅读最近六周的活跃和留存表，把产品变化、数据缺口和可能原因分列，给出两个后续验证问题。

- **适用环境**　Claude Cowork · product-management
- **准备**　产品背景、目标用户、现阶段约束和可核对的研究或项目记录。
- **用法**　从上游找到 product-management 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　检查节假日、版本变化和埋点调整。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/metrics-review) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/product-management/skills/metrics-review/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="design-kpis"></a>

### 定义关键指标口径

`design-kpis`　从一个业务问题出发明确指标含义、计算方式和防止误判的辅助指标。

**使用前请核对工具与权限**

**示例请求**

> 请定义「成功完成首次安装」这个指标，说明分子、分母、观察窗口和无法直接观测时可接受的替代信号。

- **适用环境**　Codex · Data Analytics
- **准备**　数据定义、脱敏样本和分析环境，连接数据库时优先用只读权限。
- **用法**　查看 Data Analytics 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　区分点击下载、成功安装和首次使用。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Data Analytics Maintainers
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/data-analytics/skills/design-kpis) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/skills/design-kpis/SKILL.md)
- **许可**　Proprietary　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="metric-diagnostics"></a>

### 追查指标异常

`metric-diagnostics`　从时间、分群和数据处理方式等方面查找指标变化的可能原因。

**使用前请核对工具与权限**

**示例请求**

> 本周完成率突然下降，请按渠道、设备与版本排查，先验证采集是否变化，再列需要补查的数据。

- **适用环境**　Codex · Data Analytics
- **准备**　数据定义、脱敏样本和分析环境，连接数据库时优先用只读权限。
- **用法**　查看 Data Analytics 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　把能复算的现象与解释性假设区分开。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Data Analytics Maintainers
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/data-analytics/skills/metric-diagnostics) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/skills/metric-diagnostics/SKILL.md)
- **许可**　Proprietary　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="jupyter-notebooks"></a>

### 整理分析笔记本

`jupyter-notebooks`　创建或检查可以从头运行的 Python 或 SQL 数据分析笔记本。

**使用前请核对工具与权限**

**示例请求**

> 把提供的示例 CSV 做成 Jupyter 笔记本，分成读取、质量检查、汇总和可视化四节。最后从空环境重跑。

- **适用环境**　Codex · Data Analytics
- **准备**　数据定义、脱敏样本和分析环境，连接数据库时优先用只读权限。
- **用法**　查看 Data Analytics 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　检查是否依赖本机绝对路径或隐藏变量。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Data Analytics Maintainers
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/data-analytics/skills/jupyter-notebooks) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/skills/jupyter-notebooks/SKILL.md)
- **许可**　Proprietary　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="kpi-reporting"></a>

### 制作月度指标简报

`kpi-reporting`　把指标、目标和异常整理成适合管理会议讨论的报告。

**使用前请核对工具与权限**

**示例请求**

> 用现有的项目汇总表做一页月度简报，列本月、上月和目标。没有可比数据的指标留空并注明原因。

- **适用环境**　Codex · Data Analytics
- **准备**　数据定义、脱敏样本和分析环境，连接数据库时优先用只读权限。
- **用法**　查看 Data Analytics 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　核对累计值与单月值有没有混用。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Data Analytics Maintainers
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/data-analytics/skills/kpi-reporting) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/data-analytics/skills/kpi-reporting/SKILL.md)
- **许可**　Proprietary　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="gantt-chart-visualization"></a>

### 制作项目甘特图

`gantt-chart-visualization`　以时间轴排列任务、依赖和里程碑，标出会影响交付的调整。

**使用前请核对工具与权限**

**示例请求**

> 把活动筹备表画成甘特图，标出场地确认、物料到齐和开放报名的依赖关系，周末做淡色区分。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　明确截止日是否包含当天。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/gantt-chart-visualization) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/gantt-chart-visualization/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="geospatial-and-cartographic-visualization"></a>

### 将统计数据画在地图上

`geospatial-and-cartographic-visualization`　根据地理粒度和分析目标选择分区地图、点位或比例符号。

**使用前请核对工具与权限**

**示例请求**

> 按城市展示公益阅读点分布，用圆点大小表示数量，另给按人口折算的说明，缺数据区域单独标记。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　核对区域边界版本和坐标参考系。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/geospatial-and-cartographic-visualization) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/geospatial-and-cartographic-visualization/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="accessibility-and-inclusive-visualization"></a>

### 改善图表可读性

`accessibility-and-inclusive-visualization`　使用文字、图案和键盘导航辅助用户理解仅用颜色表示的图表。

**使用前请核对工具与权限**

**示例请求**

> 请检查这张多系列折线图，增加不依赖颜色的辨识方式，并写一段附带关键数字的文字摘要。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　以灰度和键盘操作检查主要结论是否仍可读。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/accessibility-and-inclusive-visualization) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/accessibility-and-inclusive-visualization/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="node-link-and-diagram-layout"></a>

### 优化关系图布局

`node-link-and-diagram-layout`　根据树形、依赖或网络关系选择布局，减少连线相交和文字遮挡。

**使用前请核对工具与权限**

**示例请求**

> 把课程先修关系图按学习顺序排列，识别孤立节点与循环依赖。只调整布局，不更改原始关系。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　节点和有向边数量应与原数据相同。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/node-link-and-diagram-layout) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/node-link-and-diagram-layout/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="statistical-and-uncertainty-visualization"></a>

### 显示估计值的不确定性

`statistical-and-uncertainty-visualization`　在图表中同时表达样本规模、中心值、范围与差异，避免把估算当实测。

**使用前请核对工具与权限**

**示例请求**

> 把各组的平均时长及给定置信区间画在一张图上，标注样本量和区间定义，不补造缺失数据。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　误差线究竟代表什么需要在图上写明。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/statistical-and-uncertainty-visualization) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/statistical-and-uncertainty-visualization/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="testing-data-visualizations"></a>

### 核对图表与原始数据

`testing-data-visualizations`　用样本和边界输入验证图表编码、筛选联动、提示内容以及小屏表现。

**使用前请核对工具与权限**

**示例请求**

> 请检查这页仪表盘切换月份后的柱高、合计值和提示框。分别测试全零、空数组与超长分类名。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　把视觉回归和数值正确性分开验证。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/testing-data-visualizations) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/testing-data-visualizations/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)

<a id="reports-pdfs-and-slide-automation"></a>

### 排版含图表的报告

`reports-pdfs-and-slide-automation`　规划网页版数据报告转成打印页或幻灯片后的分页、注释与图表位置。

**使用前请核对工具与权限**

**示例请求**

> 把这页图表报告整理为三页 PDF，每页一个主题。保留来源注释，确保图例与图表处在同一页。

- **适用环境**　Codex · Build Web Data Visualization
- **准备**　数据样本、字段含义、展示尺寸和可以预览的网页项目。
- **用法**　查看 Build Web Data Visualization 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　分别检查打印预览、最终页数和标签截断。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization/skills/reports-pdfs-and-slide-automation) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/build-web-data-visualization/skills/reports-pdfs-and-slide-automation/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回数据分析](#cat-data) · [返回首页](../README.md)
