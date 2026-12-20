# 办公文档 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 32 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[办公文档](#cat-office)

<a id="cat-office"></a>

## 办公文档

[Excel 表格清理与汇总](#xlsx) · [中文会议纪要](#meeting-brief-zh) · [制作 PPT 演示文稿](#pptx) · [批量转换文档格式](#batch-convert) · [PDF 拆分与内容提取](#pdf) · [选择适合报表的图形](#chart-designer) · [文章翻译与精校](#baoyu-translate) · [从PDF找答案](#chat-with-pdf) · [Word 文档排版与修订](#docx) · [合作品牌资料调查](#company-research) · [邮件自动归类](#email-classifier) · [批量整理文件名](#file-organizer) · [活动报名表设计](#form-builder) · [网页内容转演示文稿](#html-to-ppt) · [整理 Markdown 格式](#baoyu-format-markdown) · [新闻监测方案](#news-monitor) · [生成图片式幻灯片](#baoyu-slide-deck) · [压缩PDF文件](#pdf-compress) · [更新 Google 幻灯片](#google-slides) · [批量填写PDF表单](#pdf-form-filler) · [给样稿加水印](#pdf-watermark) · [业务报告排版](#report-generator) · [按模板新建文档](#recipe-create-doc-from-template) · [把文档改成邮件草稿](#recipe-draft-email-from-doc) · [整理邮件附件](#recipe-save-email-attachments) · [找出网盘大文件](#recipe-find-large-files) · [规划网盘归档](#recipe-organize-drive-folder) · [复制月度工作表](#recipe-copy-sheet-for-new-month) · [制作活动反馈问卷](#recipe-create-feedback-form) · [从表格生成简报](#recipe-generate-report-from-sheet) · [沿用 Google 文档模板](#google-docs) · [梳理文档批注](#google-drive-comments)

<a id="xlsx"></a>

### Excel 表格清理与汇总

`xlsx`　合并零散的明细表，统一日期和金额格式，再用公式和图表制作能随输入变化的 Excel 汇总表。

**使用前请核对工具与权限**

**示例请求**

> 把三份月度支出 CSV 合成一个 Excel 工作簿。保留原始明细，按月份和类别用公式汇总金额，另列疑似重复的记录供我核对。

- **适用环境**　Claude Code
- **准备**　Python、openpyxl，批量处理可用 pandas，公式重算需 LibreOffice。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　重算后检查报错和未算出的公式，再改一笔金额，确认汇总随之更新。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/xlsx) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/xlsx/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="meeting-brief-zh"></a>

### 中文会议纪要

`meeting-brief-zh`　从会议速记里找出决定、负责人和期限。保留原话出处，分清已经答应的事和还在讨论的建议。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 请把下面的周会记录整理成已定事项、行动表和待确认问题。给每项标出发言编号，保留改期依据，别替缺席的人接任务。

- **适用环境**　Codex / Claude Code
- **准备**　附上会议原文。只需能读取文本的 AI 助手，无需额外脚本。
- **用法**　先按「新手指南」复制完整练习，在普通 AI 对话中试用。要安装时，将 skills/meeting-brief-zh 整个文件夹复制到练习项目的 .agents/skills/ 或 .claude/skills/ 下。
- **检查结果**　回看被改过的日期，以及提议中提到但没有表态的人。
- **费用**　本库原创技能免费提供，模型用量按所用服务计算。
- **作者或维护方**　本库原创
- **来源**　[本库原创技能](../skills/meeting-brief-zh/SKILL.md) · [本库许可](../LICENSE)
- **许可**　MIT　·　**核对日期**　2026-12-20

[查看练习](CASES.md) · [使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="pptx"></a>

### 制作 PPT 演示文稿

`pptx`　把提纲和数据做成带可编辑图表的演示文稿，也能沿用现有模板更新页面、讲者备注和图表。

**使用前请核对工具与权限**

**示例请求**

> 根据附件里的试用反馈和统计表做一份 5 页的产品复盘 PPT。用可编辑条形图比较前三类问题，最后一页列出下周行动，每页附一句讲解提示。

- **适用环境**　Claude Code
- **准备**　新建用 Node.js 和 PptxGenJS，检查用 Python、LibreOffice 和 Poppler。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　逐页预览，检查文本截断、图表标签和模板占位符，再对照原表核实数字。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/pptx) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pptx/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="batch-convert"></a>

### 批量转换文档格式

`batch-convert`　按原目录和文件类型安排转换，抽查图片、表格和分页。

**使用前请核对工具与权限**

**示例请求**

> 这里是我准备好的资料副本和希望得到的结果。这次的任务是按原目录和文件类型安排转换，抽查图片、表格和分页。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/batch-convert) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/batch-convert/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="pdf"></a>

### PDF 拆分与内容提取

`pdf`　从 PDF 提取文字或表格，按页拆分、旋转并合并文件，还能对扫描件做文字识别。

**使用前请核对工具与权限**

**示例请求**

> 从附件的产品目录 PDF 里提取第 3 至 7 页的表格，整理成包含型号、规格、单价和原始页码的 CSV，读不清的数字留空并标记。

- **适用环境**　Claude Code
- **准备**　按任务选用 pypdf 或 pdfplumber，扫描件另需文字识别工具和对应语言包。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　核对文件页序和印刷页码，抽查跨页表格的列对齐、金额小数点和识别结果。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/pdf) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/pdf/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="chart-designer"></a>

### 选择适合报表的图形

`chart-designer`　先分辨要比较趋势、占比还是差异，再选择图表和坐标。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 这里是我准备好的资料副本和希望得到的结果。请先分辨要比较趋势、占比还是差异，再选择图表和坐标。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/chart-designer) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/chart-designer/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="baoyu-translate"></a>

### 文章翻译与精校

`baoyu-translate`　按读者和用途完成初译、术语核对和译文润色，保留原有结构。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 把这份英文开源教程精译成简体中文。命令、文件路径和代码不翻译，在末尾附一份中英术语对照表。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　准备原文或素材。使用附带脚本前按说明核对 Bun、Node.js 等运行环境。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　核对数字、否定词和软件界面名称。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-translate) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-translate/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="chat-with-pdf"></a>

### 从PDF找答案

`Chat with PDF`　回答指定问题时给出对应页码，标明文件没有说明的部分。

**使用前请核对工具与权限**

**示例请求**

> 请帮我回答指定问题时给出对应页码，标明文件没有说明的部分。先展示一小段样例，保留原件并列出不能确认的内容。我会附上相关材料，信息不足先问我。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/chat-with-pdf) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/chat-with-pdf/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="docx"></a>

### Word 文档排版与修订

`docx`　把会议笔记整理成带标题、表格和页码的 Word 文档，也可以在现有文件中留下修订和批注。

**使用前请核对工具与权限**

**示例请求**

> 把附件里的筹备会笔记整理成两页 Word 纪要。首页列出已定事项，次页用表格列出任务、负责人和截止日期，缺失信息标为待确认。

- **适用环境**　Claude Code
- **准备**　新建文档用 Node.js 和 docx，预览用 LibreOffice 和 Poppler。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　逐页检查分页和表格宽度。编辑旧文件时另存副本，核对修订和批注的位置。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/docx) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/docx/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="company-research"></a>

### 合作品牌资料调查

`company-research`　根据可公开查证的资料整理业务、产品和近期动态。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，根据可公开查证的资料整理业务、产品和近期动态。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/company-research) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/company-research/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="email-classifier"></a>

### 邮件自动归类

`Email Classifier`　按主题、紧急程度和需要的动作给匿名邮件样本分类。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 请根据我提供的材料，按主题、紧急程度和需要的动作给匿名邮件样本分类。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/email-classifier) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/email-classifier/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="file-organizer"></a>

### 批量整理文件名

`File Organizer`　按日期、项目和版本制定归档方案，先展示新旧名称对照。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，按日期、项目和版本制定归档方案，先展示新旧名称对照。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/file-organizer) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/file-organizer/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="form-builder"></a>

### 活动报名表设计

`form-builder`　区分必填与可选问题，为常见输入错误准备提示。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 请帮我区分必填与可选问题，为常见输入错误准备提示。先展示一小段样例，保留原件并列出不能确认的内容。我会附上相关材料，信息不足先问我。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/form-builder) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/form-builder/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="html-to-ppt"></a>

### 网页内容转演示文稿

`html-to-ppt`　将现有网页或Markdown按主题分页，保留图表与关键数据。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，将现有网页或Markdown按主题分页，保留图表与关键数据。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/html-to-ppt) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/html-to-ppt/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="baoyu-format-markdown"></a>

### 整理 Markdown 格式

`baoyu-format-markdown`　为长文本补标题层级、摘要、列表和代码块，输出更易阅读的文档。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 将这份文字笔记整理成 Markdown，保留原句、链接和代码内容，只调整结构。另存新文件并给出改动摘要。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　准备原文或素材。使用附带脚本前按说明核对 Bun、Node.js 等运行环境。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　确认代码缩进和链接没有被改变。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-format-markdown) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-format-markdown/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="news-monitor"></a>

### 新闻监测方案

`news-monitor`　为关心的行业设置关键词、排除词、来源和摘要频率。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 请帮我为关心的行业设置关键词、排除词、来源和摘要频率。先展示一小段样例，保留原件并列出不能确认的内容。我会附上相关材料，信息不足先问我。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/news-monitor) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/news-monitor/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="baoyu-slide-deck"></a>

### 生成图片式幻灯片

`baoyu-slide-deck`　把材料分解为逐页提纲与视觉说明，再逐页生成演示图片。

**使用前请核对工具与权限**

**示例请求**

> 把这份活动介绍拆成 8 页演示稿，先给每页的结论、配图方向和统一色板。等我选定风格再生成图片。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　主题、原稿、画幅和风格偏好。出图还需可调用的图片模型或配套生图技能。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　图片式页面里的文字通常不能逐字编辑。
- **费用**　模型用量按所用客户端或 API 计费。图片生成可能另计费用，先确认张数和分辨率。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-slide-deck) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-slide-deck/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="pdf-compress"></a>

### 压缩PDF文件

`PDF Compress`　根据发送大小限制调整图片清晰度，抽查细字和附件。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，根据发送大小限制调整图片清晰度，抽查细字和附件。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/pdf-compress) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/pdf-compress/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="google-slides"></a>

### 更新 Google 幻灯片

`google-slides`　从已有的 Google 幻灯片中提取版式、配色和字号，沿用原有风格更新汇报或修复页面布局。

**使用前请核对工具与权限**

**示例请求**

> 请以上月的 Google 幻灯片为模板另做一份本月汇报，按附件更新前三页的数据和结论，保留原件，逐页检查文字溢出和图表对齐。

- **适用环境**　Codex · Google Drive
- **准备**　需连接 Google Drive，能读取已有的 Google 幻灯片并保存目标文件。
- **用法**　在 Codex 的插件目录查找 Google Drive，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　适合已有原生模板或演示文稿的任务。交付前查看每一页，确认旧数据没有残留。
- **费用**　需核对 Codex 账户和插件的使用条件。还需相应服务账号，功能和费用取决于服务方案。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/google-drive/skills/google-slides) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/google-drive/skills/google-slides/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="pdf-form-filler"></a>

### 批量填写PDF表单

`PDF Form Filler`　将表格字段映射到PDF表单，先用一行虚构数据预览。

**使用前请核对工具与权限**

**示例请求**

> 这里是我准备好的资料副本和希望得到的结果。这次的任务是将表格字段映射到PDF表单，先用一行虚构数据预览。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/pdf-form-filler) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/pdf-form-filler/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="pdf-watermark"></a>

### 给样稿加水印

`PDF Watermark`　给待审文件标明版本与用途，检查有无遮挡正文。

**使用前请核对工具与权限**

**示例请求**

> 这里是我准备好的资料副本和希望得到的结果。这次的任务是给待审文件标明版本与用途，检查有无遮挡正文。先展示一小段样例，保留原件并列出不能确认的内容。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/pdf-watermark) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/pdf-watermark/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="report-generator"></a>

### 业务报告排版

`report-generator`　将已有数据和结论分配到摘要、正文和附录。

**使用前请核对工具与权限**

**示例请求**

> 请帮我将已有数据和结论分配到摘要、正文和附录。先展示一小段样例，保留原件并列出不能确认的内容。我会附上相关材料，信息不足先问我。

- **适用环境**　Claude 等助手与办公工具
- **准备**　文件副本、目标格式和交付要求。按说明核对文件处理环境或服务连接。
- **用法**　按来源目录的 SKILL.md 核对配套文件，在兼容助手中启用对应技能。先用样本验证，再接入真实资料。
- **检查结果**　抽查原文件与输出的对应关系，确认数字、格式和隐私信息处理正确。
- **费用**　使用 AI 助手可能消耗订阅额度或按量计费。
- **作者或维护方**　Claude Office Skills 社区
- **来源**　[Claude Office Skills 社区 · claude-office-skills/skills](https://github.com/claude-office-skills/skills) · [上游目录](https://github.com/claude-office-skills/skills/tree/main/report-generator) · [核对时的 SKILL.md（9c4c7d5c）](https://github.com/claude-office-skills/skills/blob/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/report-generator/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-create-doc-from-template"></a>

### 按模板新建文档

`recipe-create-doc-from-template`　复制 Google 文档模板，用当次资料填写占位符，保留原稿。

**使用前请核对工具与权限**

**示例请求**

> 用月报模板和本月材料生成一份新草稿，列出没有对应数据的占位符，保留模板，不新增共享权限。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　核对旧月份、旧收件人和空白字段。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-create-doc-from-template) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-create-doc-from-template/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-draft-email-from-doc"></a>

### 把文档改成邮件草稿

`recipe-draft-email-from-doc`　从 Google 文档提取适合邮件的正文和主题。

**使用前请核对工具与权限**

**示例请求**

> 把这份更新公告改成发给测试用户的邮件草稿，控制在 200 字内。保留试用截止日，不发送。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　避免复制文档内部批注和讨论。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-draft-email-from-doc) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-draft-email-from-doc/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-save-email-attachments"></a>

### 整理邮件附件

`recipe-save-email-attachments`　按指定主题定位邮件中的附件，规划保存到网盘的目录。

**使用前请核对工具与权限**

**示例请求**

> 找出本月带有「活动海报」主题的邮件附件，列文件名、大小及同名冲突。确认清单后再保存到指定目录。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　不要打开来源不明的附件。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-save-email-attachments) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-save-email-attachments/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-find-large-files"></a>

### 找出网盘大文件

`recipe-find-large-files`　在 Google Drive 中按占用空间查找文件，整理可供复核的清单。

**使用前请核对工具与权限**

**示例请求**

> 只读列出我个人网盘最大的 20 个文件，附最后修改时间和路径。跳过共享盘，不做移动或删除。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　文件大不代表可以删除。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-find-large-files) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-find-large-files/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-organize-drive-folder"></a>

### 规划网盘归档

`recipe-organize-drive-folder`　为杂乱的文件夹设计子目录和文件移动清单。

**使用前请核对工具与权限**

**示例请求**

> 将这批项目文件按年份和项目分类，先用表格展示原路径与建议路径，遇到同名项单列，不移动文件。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　核对移动后共享权限是否会变化。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-organize-drive-folder) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-organize-drive-folder/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-copy-sheet-for-new-month"></a>

### 复制月度工作表

`recipe-copy-sheet-for-new-month`　根据已有模板创建下个月的跟踪页并保留原有结构。

**使用前请核对工具与权限**

**示例请求**

> 请从本月空白模板另建下月使用的标签页，先检查同名页是否已存在，保留公式、样式和校验规则。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　确保公式没有继续引用旧月份。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-copy-sheet-for-new-month) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-copy-sheet-for-new-month/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-create-feedback-form"></a>

### 制作活动反馈问卷

`recipe-create-feedback-form`　用 Google Forms 的量表和开放问题收集活动反馈。

**使用前请核对工具与权限**

**示例请求**

> 根据本次读书会安排起草 4 道评分题和 1 道开放题，不采集姓名和邮箱。先展示题目与必填设置，不分发。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　检查是否默认要求登录或采集邮箱。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-create-feedback-form) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-create-feedback-form/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="recipe-generate-report-from-sheet"></a>

### 从表格生成简报

`recipe-generate-report-from-sheet`　把 Google 表格里的关键数字和变化整理到有层次的文档里。

**使用前请核对工具与权限**

**示例请求**

> 用报名汇总表制作一页周报草稿，给出报名、到场、取消三个指标和数据范围。原始名单不要写进报告。

- **适用环境**　gws · Google Workspace
- **准备**　Google 账号、gws 命令行与所用 API 的授权。先核对可读写的文件、邮件或日历。
- **用法**　按仓库说明配置 gws 和所需技能，先用测试账号或副本预览。发信、改日程、分享前逐项确认。
- **检查结果**　对照原表抽查每个指标的分母。
- **费用**　确认所用 Workspace 方案、API 配额与模型用量。
- **作者或维护方**　Google Workspace CLI 社区
- **来源**　[Google Workspace CLI 社区 · googleworkspace/cli](https://github.com/googleworkspace/cli) · [上游目录](https://github.com/googleworkspace/cli/tree/main/skills/recipe-generate-report-from-sheet) · [核对时的 SKILL.md（a03c82b8）](https://github.com/googleworkspace/cli/blob/a03c82b813732736e64d62910fd98f48b01a40c7/skills/recipe-generate-report-from-sheet/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="google-docs"></a>

### 沿用 Google 文档模板

`google-docs`　根据已有 Google 文档的样式与结构起草或更新原生文档。

**使用前请核对工具与权限**

**示例请求**

> 用这份范本新建一份活动通知草稿，保持原来的标题级别和列表样式，缺少的日期地点留空，不对外分享。

- **适用环境**　Codex · Google Drive
- **准备**　在插件中连接 Google 账号，提供有权访问的文档或文件链接。
- **用法**　查看 Google Drive 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　检查原模板是否保持不变。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/google-drive/skills/google-docs) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/google-drive/skills/google-docs/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)

<a id="google-drive-comments"></a>

### 梳理文档批注

`google-drive-comments`　整理 Google 文档、表格和幻灯片中的批注语境并准备逐条回应。

**使用前请核对工具与权限**

**示例请求**

> 只读检查我给的文档，按段落列出未解决批注，建议回复和需补材料。先不发送回复或标记已解决。

- **适用环境**　Codex · Google Drive
- **准备**　在插件中连接 Google 账号，提供有权访问的文档或文件链接。
- **用法**　查看 Google Drive 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　先核实批注所在段落和最新讨论。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　OpenAI
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/google-drive/skills/google-drive-comments) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/google-drive/skills/google-drive-comments/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回办公文档](#cat-office) · [返回首页](../README.md)
