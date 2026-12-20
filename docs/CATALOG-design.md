# 设计创作 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 49 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[设计创作](#cat-design)

<a id="cat-design"></a>

## 设计创作

[绘制可编辑的知识画布](#json-canvas) · [长文分段配图](#space-ai-article-illustration) · [使用 Canva 制作品牌演示](#canva-branded-presentation) · [架构图可视化](#space-architecture-diagram) · [网页界面设计与实现](#frontend-design) · [评审界面层级](#design-critique) · [品牌网页视觉方案](#space-brand-ui-design) · [网页交互图表](#space-chart-html-plus) · [品牌标志方向探索](#space-logo-generator) · [Markdown转分享海报](#space-markdown-poster) · [将 Figma 设计稿做成页面](#figma-design-to-code) · [文字转流程图](#space-mermaid-diagram) · [原创海报与静态视觉设计](#canvas-design) · [故事分镜图组](#space-storyboard-generator) · [文档与网页主题搭配](#theme-factory) · [可交互的生成艺术](#algorithmic-art) · [Anthropic 品牌配色与字体](#brand-guidelines) · [绘制流程与架构图](#baoyu-diagram) · [统一一组照片的色调](#adobe-batch-edit-photos) · [批量压缩图片](#baoyu-compress-image) · [制作产品样机效果图](#adobe-create-mockups) · [把一页材料做成信息图](#baoyu-infographic) · [从模板设计活动海报](#adobe-design-from-template) · [多模型生成配图](#baoyu-image-gen) · [核对 Canva 品牌规范](#canva-brand-check) · [批量生成活动证书](#canva-bulk-create) · [逐条落实设计批注](#canva-implement-feedback) · [翻译海报中的文字](#canva-translate-design) · [从代码整理 Figma 组件库](#figma-generate-library) · [整理 FigJam 协作白板](#figma-use-figjam) · [检查无障碍体验](#accessibility-review) · [核对 SwiftUI 实现](#figma-swiftui) · [整理设计交付说明](#design-handoff) · [梳理设计系统](#design-system) · [改写按钮和错误提示](#ux-copy) · [社媒配图生成](#ai-image-gen) · [社媒卡片视觉规范](#card-design) · [语录分享卡](#card-quote) · [小红书卡片渲染](#card-xiaohongshu) · [社媒数据图表](#chart-visualization) · [双栏对比卡片](#comparison-card) · [图片尺寸与留白](#image-editing) · [低清图片放大](#image-enhance) · [信息图结构设计](#dsh-infographic) · [自制表情包](#meme-generator) · [文章大纲转思维导图](#mindmap) · [竖屏营销海报](#poster-hero) · [图片去背景与换底色](#remove-bg) · [常用版式模板库](#template-library)

<a id="json-canvas"></a>

### 绘制可编辑的知识画布

`json-canvas`　把计划或知识点排成卡片，用分组和箭头表示关系，生成可在 Obsidian 中编辑的画布。

**使用前请核对工具与权限**

**示例请求**

> 把「选题、调研、初稿、校对、发布」画成从左到右的流程图，在校对处加一条退回初稿的箭头，输出可编辑的 .canvas 文件。

- **适用环境**　Agent Skills · Obsidian
- **准备**　提供要点和关系，用支持 JSON Canvas 的应用打开。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　检查箭头是否连到正确的卡片，并在画布中查看有无重叠。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Obsidian
- **来源**　[Obsidian · obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · [上游目录](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/json-canvas) · [核对时的 SKILL.md（43d0e1fa）](https://github.com/obsidianmd/obsidian-skills/blob/43d0e1faa2c671b07264cfd5e2406d6f5745eba5/plugins/obsidian/skills/json-canvas/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[查看练习](CASES.md) · [使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-ai-article-illustration"></a>

### 长文分段配图

`space-ai-article-illustration`　根据段落含义选择需要插图的位置，统一多张配图的风格。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请根据段落含义选择需要插图的位置，统一多张配图的风格。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-ai-article-illustration) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-ai-article-illustration/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="canva-branded-presentation"></a>

### 使用 Canva 制作品牌演示

`canva-branded-presentation`　将已有提纲整理成沿用品牌资产的 Canva 演示文稿。

**使用前请核对工具与权限**

**示例请求**

> 把这份产品培训提纲做成 6 页内训演示，复用指定的品牌字体和颜色，留一页现场演示说明，另建副本。

- **适用环境**　Codex · Canva
- **准备**　已连接的 Canva 账号、设计链接或品牌素材，以及相应访问权限。
- **用法**　查看 Canva 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　检查品牌素材可用范围和每页信息量。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Canva Pty Ltd.
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/canva/skills/canva-branded-presentation) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/canva/skills/canva-branded-presentation/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-architecture-diagram"></a>

### 架构图可视化

`space-architecture-diagram`　将系统模块和信息流转关系画成有明确方向的图。

**使用前请核对工具与权限**

**示例请求**

> 请帮我将系统模块和信息流转关系画成有明确方向的图。先给一版排版或制作方案，标出需要补齐的内容和预览方法。我会附上相关材料，信息不足先问我。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-architecture-diagram) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-architecture-diagram/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="frontend-design"></a>

### 网页界面设计与实现

`frontend-design`　围绕产品用途和目标用户设计页面，选择合适的排版、配色和布局，写出可预览的前端界面。

**使用前请核对工具与权限**

**示例请求**

> 为一家社区旧书店做一个适配手机的单页网站。用旧报纸的分栏排版展示本周新书、以书换书规则和营业时间，提供可运行的 HTML 和 CSS。

- **适用环境**　Claude Code
- **准备**　说明页面用途与目标用户，准备浏览器预览环境。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　用真实长度的文案检查窄屏换行、文字对比度和按钮是否可操作。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/frontend-design) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="design-critique"></a>

### 评审界面层级

`design-critique`　从使用任务出发检查视觉重点、一致性和下一步操作是否清楚。

**使用前请核对工具与权限**

**示例请求**

> 新用户在这张截图里要找到安装入口，请指出视线会先落在哪里、哪里容易误点，再按影响排前三项。

- **适用环境**　Claude Cowork · design
- **准备**　设计稿、交互状态或界面文案，以及产品使用场景。
- **用法**　从上游找到 design 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　每个建议应指向具体页面元素。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/design-critique) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/design-critique/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-brand-ui-design"></a>

### 品牌网页视觉方案

`space-brand-ui-design`　根据品牌特点安排页面色彩、字体、组件与版面层级。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。这次的任务是根据品牌特点安排页面色彩、字体、组件与版面层级。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-brand-ui-design) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-brand-ui-design/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-chart-html-plus"></a>

### 网页交互图表

`space-chart-html-plus`　选择适合数据结构的网页图表，并核对标签与数值。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请选择适合数据结构的网页图表，并核对标签与数值。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-chart-html-plus) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-chart-html-plus/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-logo-generator"></a>

### 品牌标志方向探索

`space-logo-generator`　根据品牌用途比较多种原创标志方向和小尺寸辨识度。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请根据品牌用途比较多种原创标志方向和小尺寸辨识度。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-logo-generator) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-logo-generator/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-markdown-poster"></a>

### Markdown转分享海报

`space-markdown-poster`　将文字摘要按重点、金句和署名排成可分享海报。

**使用前请核对工具与权限**

**示例请求**

> 请帮我将文字摘要按重点、金句和署名排成可分享海报。先给一版排版或制作方案，标出需要补齐的内容和预览方法。我会附上相关材料，信息不足先问我。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-markdown-poster) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-markdown-poster/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="figma-design-to-code"></a>

### 将 Figma 设计稿做成页面

`figma-design-to-code`　读取 Figma 中选定的设计，复用项目现有组件和样式实现界面，再对照设计稿检查细节。

**使用前请核对工具与权限**

**示例请求**

> 按我提供的 Figma 节点链接实现搜索栏，复用项目的输入框和按钮组件。分别检查桌面与手机宽度下的间距、字号和图标位置，列出差异。

- **适用环境**　Codex · Figma
- **准备**　需连接 Figma，能读取设计节点，并能编辑目标项目代码。
- **用法**　在 Codex 的插件目录查找 Figma，查看插件包含的技能及访问范围。按需要启用对应插件和连接。仅复制说明文件不能替代插件依赖。
- **检查结果**　只读取设计稿，不回写 Figma。对照设计图验证结果，使用前查看 Figma 开发者条款。
- **费用**　需核对 Codex 账户和插件的使用条件。还需相应服务账号，功能和费用取决于服务方案。
- **作者或维护方**　Figma
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/figma/skills/figma-design-to-code) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/figma/skills/figma-design-to-code/SKILL.md)
- **许可**　Figma Developer Terms　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-mermaid-diagram"></a>

### 文字转流程图

`space-mermaid-diagram`　把操作步骤、分支条件和返回路径转成可编辑的Mermaid图。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。这次的任务是把操作步骤、分支条件和返回路径转成可编辑的Mermaid图。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-mermaid-diagram) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-mermaid-diagram/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="canvas-design"></a>

### 原创海报与静态视觉设计

`canvas-design`　根据活动主题确定视觉风格，用图形、字体和留白设计原创海报或封面，导出 PNG 或 PDF。

**使用前请核对工具与权限**

**示例请求**

> 为「夜间植物园」做一张竖版 A3 海报。用深蓝底色和银白叶脉表现月光，只保留标题、周六晚七点和温室入口，导出 PDF 和 PNG 预览图。

- **适用环境**　Claude Code
- **准备**　需要绘图和文件导出工具，中文文案需可用的中文字体。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　导出后检查中文缺字、文字重叠和页面边距，印刷前核实成品尺寸。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/canvas-design) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="space-storyboard-generator"></a>

### 故事分镜图组

`space-storyboard-generator`　把短故事分成构图连续的画格，统一角色和场景设定。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请把短故事分成构图连续的画格，统一角色和场景设定。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　Design Buddy 与 AI 助手
- **准备**　准备文字或设计素材，核对所选技能需要的图片接口、浏览器或本地脚本。
- **用法**　打开原仓库核对服务和环境要求。先列制作方案，确认素材能否外传、用量与价格后再处理小样。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　SpaceZephyr
- **来源**　[SpaceZephyr · Design Buddy · SpaceZephyr/design-buddy](https://github.com/SpaceZephyr/design-buddy) · [上游目录](https://github.com/SpaceZephyr/design-buddy/tree/main/space-storyboard-generator) · [核对时的 SKILL.md（f1d835f7）](https://github.com/SpaceZephyr/design-buddy/blob/f1d835f7fd56a637912eab5f79e83a9413388530/space-storyboard-generator/SKILL.md)
- **许可**　未见明确许可，参见作者说明　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="theme-factory"></a>

### 文档与网页主题搭配

`theme-factory`　从十套预设主题中挑选配色和字体，或定制新主题，让幻灯片、报告和网页保持一致的视觉风格。

**使用前请核对工具与权限**

**示例请求**

> 先展示主题样本，推荐两套适合海洋科普讲座的方案。等我选定后，把所选字体和配色应用到附件的整套幻灯片，保留原文与图表数据。

- **适用环境**　Claude Code
- **准备**　需要技能自带的主题样本、主题文件和可编辑的原稿。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　确认主题后再批量应用，检查中文字体替换、图表辨识度和浅色文字的对比度。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/theme-factory) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/theme-factory/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="algorithmic-art"></a>

### 可交互的生成艺术

`algorithmic-art`　用 p5.js 把风、波浪或粒子运动变成可调节的网页作品，输入相同的随机种子即可重现构图。

**使用前请核对工具与权限**

**示例请求**

> 做一个模拟风吹麦田的交互网页，用细线表现麦穗。提供风向、密度和颜色控件，支持输入随机种子复现构图，并提供随机切换按钮。

- **适用环境**　Claude Code
- **准备**　需要自带的网页模板和浏览器，默认通过网络加载 p5.js。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　测试相同种子和参数能否重现画面。离线展示前先确认脚本可以加载。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/algorithmic-art/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="brand-guidelines"></a>

### Anthropic 品牌配色与字体

`brand-guidelines`　按 Anthropic 的品牌规范调整文稿和幻灯片的标题、正文、背景与图形颜色，统一视觉样式。

**使用前请核对工具与权限**

**示例请求**

> 把附件里的英文技术分享幻灯片调整为 Anthropic 配色和字体。保留原文及图表数值，列出实际使用的字体和替代字体，另存为演示副本。

- **适用环境**　Claude Code
- **准备**　优先使用 Poppins 和 Lora，缺失时可改用 Arial 和 Georgia。
- **用法**　先读 SKILL.md 和目录内脚本。若许可允许并满足依赖，把完整目录放入适配客户端的项目技能目录，按下方指南检查是否识别。
- **检查结果**　这套规范仅适用于 Anthropic 风格。展示时避免暗示官方背书，中文另需检查字体覆盖。
- **费用**　模型用量按所用客户端或 API 计费。额外软件及服务的价格需另行核对。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/skills](https://github.com/anthropics/skills) · [上游目录](https://github.com/anthropics/skills/tree/main/skills/brand-guidelines) · [核对时的 SKILL.md（c82f95bc）](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/brand-guidelines/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="baoyu-diagram"></a>

### 绘制流程与架构图

`baoyu-diagram`　将系统关系、处理步骤和分支条件画成可换主题的示意图。

**使用前请核对工具与权限**

**示例请求**

> 请把选题、写稿、审核和发布画成流程图。审核不通过要回到写稿，提供明暗两种主题。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　准备原文或素材。使用附带脚本前按说明核对 Bun、Node.js 等运行环境。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　检查退回箭头有没有指错节点。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-diagram) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-diagram/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="adobe-batch-edit-photos"></a>

### 统一一组照片的色调

`adobe-batch-edit-photos`　通过 Adobe 工具给多张照片应用协调的曝光和色彩处理。

**使用前请核对工具与权限**

**示例请求**

> 先在两张样片上统一白平衡和明暗，保留商品原本的颜色。给对比预览，确认后再处理整组副本。

- **适用环境**　Codex · Adobe
- **准备**　可用的 Adobe 连接与有权处理的素材，先留好原件。
- **用法**　查看 Adobe 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　亮场和暗场各抽一张检查细节。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Adobe Inc
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/adobe/skills/adobe-batch-edit-photos) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/adobe/skills/adobe-batch-edit-photos/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="baoyu-compress-image"></a>

### 批量压缩图片

`baoyu-compress-image`　把图片转换为 WebP 或 PNG，缩小网页和文章的素材体积。

**使用前请核对工具与权限**

**示例请求**

> 把这组 PNG 截图的副本转成 WebP，保留原图，列出每张处理前后的大小并标明文字模糊的图片。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　准备原文或素材。使用附带脚本前按说明核对 Bun、Node.js 等运行环境。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　保留透明区域，抽查细小文字。
- **费用**　模型用量按所用客户端或 API 计费。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-compress-image) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-compress-image/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="adobe-create-mockups"></a>

### 制作产品样机效果图

`adobe-create-mockups`　将已有标志或设计放进物品与场景，预览实际应用效果。

**使用前请核对工具与权限**

**示例请求**

> 把我提供的原创标志放到米色帆布袋与白色笔记本上，各做一张正面样机，保留原图比例。

- **适用环境**　Codex · Adobe
- **准备**　可用的 Adobe 连接与有权处理的素材，先留好原件。
- **用法**　查看 Adobe 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　透视与材质变化不应破坏标志形状。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Adobe Inc
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/adobe/skills/adobe-create-mockups) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/adobe/skills/adobe-create-mockups/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="baoyu-infographic"></a>

### 把一页材料做成信息图

`baoyu-infographic`　从数据与文字中选合适的布局，用一张图表达对比、过程或层级。

**使用前请核对工具与权限**

**示例请求**

> 把 4 款笔记工具的离线、同步和导出能力做成一张比较图。只用给定资料，未知项标问号。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　主题、原稿、画幅和风格偏好。出图还需可调用的图片模型或配套生图技能。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　核对图例与每个数值的来源。
- **费用**　模型用量按所用客户端或 API 计费。图片生成可能另计费用，先确认张数和分辨率。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-infographic) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-infographic/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="adobe-design-from-template"></a>

### 从模板设计活动海报

`adobe-design-from-template`　选择 Adobe Express 模板，替换活动标题、地点和视觉素材。

**使用前请核对工具与权限**

**示例请求**

> 根据这份读书会简报找两款适合打印的模板，先说明图片授权和可编辑区域，再做一张 A4 草稿。

- **适用环境**　Codex · Adobe
- **准备**　可用的 Adobe 连接与有权处理的素材，先留好原件。
- **用法**　查看 Adobe 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　检查付费素材与打印尺寸。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Adobe Inc
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/adobe/skills/adobe-design-from-template) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/adobe/skills/adobe-design-from-template/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="baoyu-image-gen"></a>

### 多模型生成配图

`baoyu-image-gen`　根据任务在配置好的图像服务中选择引擎，设置比例和参考图。

**使用前请核对工具与权限**

**示例请求**

> 为这篇咖啡器具指南设计三组无字配图提示，横向 16 比 9。列出需要的模型和额度，未经确认不要调用。

- **适用环境**　支持 Agent Skills 的助手 · 宝玉工具集
- **准备**　主题、原稿、画幅和风格偏好。出图还需可调用的图片模型或配套生图技能。
- **用法**　按仓库说明选择对应技能及依赖，先用一份样稿预览，保留源文件。
- **检查结果**　需要可用的图像服务，核实素材权限与计费。
- **费用**　模型用量按所用客户端或 API 计费。图片生成可能另计费用，先确认张数和分辨率。
- **作者或维护方**　宝玉 JimLiu
- **来源**　[宝玉 JimLiu · JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) · [上游目录](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-image-gen) · [核对时的 SKILL.md（bf1ff076）](https://github.com/JimLiu/baoyu-skills/blob/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c/skills/baoyu-image-gen/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="canva-brand-check"></a>

### 核对 Canva 品牌规范

`canva-brand-check`　对照已有品牌套件找出偏离规定的配色、字体或标志用法。

**使用前请核对工具与权限**

**示例请求**

> 请检查这一套宣传页，逐页列出和品牌套件不一致的颜色或字体，并给出替换建议，先不修改。

- **适用环境**　Codex · Canva
- **准备**　已连接的 Canva 账号、设计链接或品牌素材，以及相应访问权限。
- **用法**　查看 Canva 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　确认选中正确的品牌套件。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Canva Pty Ltd.
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/canva/skills/canva-brand-check) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/canva/skills/canva-brand-check/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="canva-bulk-create"></a>

### 批量生成活动证书

`canva-bulk-create`　把表格中的文字字段映射到 Canva 可自动填充的品牌模板。

**使用前请核对工具与权限**

**示例请求**

> 按这张虚构姓名表生成结课证书样张，先做短姓名和最长姓名两张。确认版式后再考虑批量处理。

- **适用环境**　Codex · Canva
- **准备**　已连接的 Canva 账号、设计链接或品牌素材，以及相应访问权限。
- **用法**　查看 Canva 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　需要可自动填充的模板，核对字段错位和溢出。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Canva Pty Ltd.
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/canva/skills/canva-bulk-create) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/canva/skills/canva-bulk-create/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="canva-implement-feedback"></a>

### 逐条落实设计批注

`canva-implement-feedback`　读取设计中的评论，整理具体修改与互相冲突的反馈。

**使用前请核对工具与权限**

**示例请求**

> 按页面整理这份 Canva 设计的评审批注，标出相互矛盾的要求。先给改动清单，不修改原件或关闭评论。

- **适用环境**　Codex · Canva
- **准备**　已连接的 Canva 账号、设计链接或品牌素材，以及相应访问权限。
- **用法**　查看 Canva 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　检查每条修改与原始批注的对应关系。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Canva Pty Ltd.
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/canva/skills/canva-implement-feedback) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/canva/skills/canva-implement-feedback/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="canva-translate-design"></a>

### 翻译海报中的文字

`canva-translate-design`　在保留原设计的前提下制作其他语言的版本，改善文字适配。

**使用前请核对工具与权限**

**示例请求**

> 把活动海报复制一份并译成英文，保留网址和品牌名。对超出原文本框的位置给出短版替代。

- **适用环境**　Codex · Canva
- **准备**　已连接的 Canva 账号、设计链接或品牌素材，以及相应访问权限。
- **用法**　查看 Canva 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　复查日期写法、字体和长词断行。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Canva Pty Ltd.
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/canva/skills/canva-translate-design) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/canva/skills/canva-translate-design/SKILL.md)
- **许可**　插件清单未标明，参见上游条款　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="figma-generate-library"></a>

### 从代码整理 Figma 组件库

`figma-generate-library`　从现有界面代码提取可复用的样式和组件，准备设计系统。

**使用前请核对工具与权限**

**示例请求**

> 请梳理当前项目的按钮、标签与输入框，给一份 Figma 组件库创建清单，状态不全的列为待补，先不写入。

- **适用环境**　Codex · Figma
- **准备**　Figma 插件连接、文件或节点链接，确认设计稿和目标项目的访问范围。
- **用法**　查看 Figma 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　设计变量要能回溯到代码中的定义。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Figma
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/figma/skills/figma-generate-library) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/figma/skills/figma-generate-library/SKILL.md)
- **许可**　Figma Developer Terms　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="figma-use-figjam"></a>

### 整理 FigJam 协作白板

`figma-use-figjam`　将讨论要点按关系和阶段组织成可供协作的白板。

**使用前请核对工具与权限**

**示例请求**

> 把这组需求便签分成已确认、仍有争议和下一轮验证三栏，保留原编号，先给 FigJam 布局草图。

- **适用环境**　Codex · Figma
- **准备**　Figma 插件连接、文件或节点链接，确认设计稿和目标项目的访问范围。
- **用法**　查看 Figma 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　勿覆盖他人的便签和未解决评论。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Figma
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/figma/skills/figma-use-figjam) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/figma/skills/figma-use-figjam/SKILL.md)
- **许可**　Figma Developer Terms　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="accessibility-review"></a>

### 检查无障碍体验

`accessibility-review`　围绕键盘操作、对比度和可读性审核页面或设计稿。

**使用前请核对工具与权限**

**示例请求**

> 依据提供的注册页面检查可见标签、焦点顺序和颜色对比，说明哪些问题必须等到真实页面才能确认。

- **适用环境**　Claude Cowork · design
- **准备**　设计稿、交互状态或界面文案，以及产品使用场景。
- **用法**　从上游找到 design 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　不能仅凭截图判断读屏软件是否可用。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/accessibility-review) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/accessibility-review/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="figma-swiftui"></a>

### 核对 SwiftUI 实现

`figma-swiftui`　把 SwiftUI 界面和设计稿中的布局、组件与样式对应起来。

**使用前请核对工具与权限**

**示例请求**

> 对照这张 Figma 设置页和现有 SwiftUI 代码，检查边距、字体与深色模式，给出最小实现建议。

- **适用环境**　Codex · Figma
- **准备**　Figma 插件连接、文件或节点链接，确认设计稿和目标项目的访问范围。
- **用法**　查看 Figma 插件说明，在 Codex 中启用所需工具。先核对权限和预览，再决定是否写入或分享。
- **检查结果**　用动态字体和小屏设备核对。
- **费用**　核对 Codex 用量与插件所用服务的方案，可能需要额外订阅或额度。
- **作者或维护方**　Figma
- **来源**　[OpenAI · openai/plugins](https://github.com/openai/plugins) · [上游目录](https://github.com/openai/plugins/tree/main/plugins/figma/skills/figma-swiftui) · [核对时的 SKILL.md（9eb71b6f）](https://github.com/openai/plugins/blob/9eb71b6f05d57134d5f7ec35875f9e6bf0338eb4/plugins/figma/skills/figma-swiftui/SKILL.md)
- **许可**　Figma Developer Terms　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="design-handoff"></a>

### 整理设计交付说明

`design-handoff`　从设计稿提取组件尺寸、间距、异常状态与交互细节。

**使用前请核对工具与权限**

**示例请求**

> 为这张搜索页整理开发说明，列出组件、间距、加载、空状态和手机布局，看不到的细节记成问题。

- **适用环境**　Claude Cowork · design
- **准备**　设计稿、交互状态或界面文案，以及产品使用场景。
- **用法**　从上游找到 design 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　未经确认的尺寸不要冒充设计标注。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/design-handoff) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/design-handoff/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="design-system"></a>

### 梳理设计系统

`design-system`　对比同类组件的实际用法，找出重复变体和缺少的规范。

**使用前请核对工具与权限**

**示例请求**

> 盘点这三个页面里出现的输入框，比较边框、字号、错误提示和禁用状态，建议一组可复用规则。

- **适用环境**　Claude Cowork · design
- **准备**　设计稿、交互状态或界面文案，以及产品使用场景。
- **用法**　从上游找到 design 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　确认不同状态在没有颜色时仍可区分。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/design-system) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/design-system/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="ux-copy"></a>

### 改写按钮和错误提示

`ux-copy`　根据当前操作和下一步动作，优化输入框、空状态与报错文案。

**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。

**示例请求**

> 把「操作失败」改成文件太大、网络中断和格式不支持三种提示，每条附一个用户能立即采取的动作。

- **适用环境**　Claude Cowork · design
- **准备**　设计稿、交互状态或界面文案，以及产品使用场景。
- **用法**　从上游找到 design 插件，启用后指定任务。涉及在线资料时只连接需要的服务。
- **检查结果**　避免显示内部错误细节或假装操作已完成。
- **费用**　确认 Claude 使用方案及所连接工作区的访问和计费条件。
- **作者或维护方**　Anthropic
- **来源**　[Anthropic · anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) · [上游目录](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills/ux-copy) · [核对时的 SKILL.md（cda82fc8）](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/design/skills/ux-copy/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="ai-image-gen"></a>

### 社媒配图生成

`ai-image-gen`　对照主题与平台尺寸给出文生图和参考图改版方案。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请对照主题与平台尺寸给出文生图和参考图改版方案。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/ai-image-gen) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/ai-image-gen/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="card-design"></a>

### 社媒卡片视觉规范

`card-design`　统一卡片的中文字体、配色、边距和内容层级。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请统一卡片的中文字体、配色、边距和内容层级。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/card-design) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/card-design/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="card-quote"></a>

### 语录分享卡

`card-quote`　将一条可溯源的引语和作者名排成适合转发的图片。

**使用前请核对工具与权限**

**示例请求**

> 请帮我将一条可溯源的引语和作者名排成适合转发的图片。先给一版排版或制作方案，标出需要补齐的内容和预览方法。我会附上相关材料，信息不足先问我。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/card-quote) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/card-quote/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="card-xiaohongshu"></a>

### 小红书卡片渲染

`card-xiaohongshu`　把现成卡片文字排成竖版图片，检查长句溢出与分页。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。这次的任务是把现成卡片文字排成竖版图片，检查长句溢出与分页。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/card-xiaohongshu) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/card-xiaohongshu/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="chart-visualization"></a>

### 社媒数据图表

`chart-visualization`　把表格中最值得解释的变化转成移动端能读懂的图表。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，把表格中最值得解释的变化转成移动端能读懂的图表。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/chart-visualization) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/chart-visualization/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="comparison-card"></a>

### 双栏对比卡片

`comparison-card`　把两个方案的同类参数对齐，突出关键差异与限制条件。

**使用前请核对工具与权限**

**示例请求**

> 请帮我把两个方案的同类参数对齐，突出关键差异与限制条件。先给一版排版或制作方案，标出需要补齐的内容和预览方法。我会附上相关材料，信息不足先问我。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/comparison-card) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/comparison-card/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="image-editing"></a>

### 图片尺寸与留白

`image-editing`　按平台尺寸裁图、缩放或补边，保留主要内容。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，按平台尺寸裁图、缩放或补边，保留主要内容。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/image-editing) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/image-editing/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="image-enhance"></a>

### 低清图片放大

`image-enhance`　放大可用图片并抽查细字、纹理和边缘有没有失真。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请放大可用图片并抽查细字、纹理和边缘有没有失真。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/image-enhance) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/image-enhance/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="dsh-infographic"></a>

### 信息图结构设计

`infographic`　把数据或文字转成静态或动态信息图，比较两种形式的阅读节奏。

**使用前请核对工具与权限**

**示例请求**

> 请把活动报名流程排成静态信息图，再标注做成动图时各步的出现顺序。给出每一步的简短文案和预览检查点。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/infographic) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/infographic/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="meme-generator"></a>

### 自制表情包

`meme-generator`　用授权图片添加简短对白，检查小尺寸下的辨识度。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。这次的任务是用授权图片添加简短对白，检查小尺寸下的辨识度。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/meme-generator) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/meme-generator/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="mindmap"></a>

### 文章大纲转思维导图

`mindmap`　把标题层次转成分支，检查分支归属和重复节点。

**使用前请核对工具与权限**

**示例请求**

> 请根据我提供的材料，把标题层次转成分支，检查分支归属和重复节点。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/mindmap) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/mindmap/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="poster-hero"></a>

### 竖屏营销海报

`poster-hero`　在手机全屏画面中安排主标题、利益点和活动入口。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。请在手机全屏画面中安排主标题、利益点和活动入口。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/poster-hero) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/poster-hero/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="remove-bg"></a>

### 图片去背景与换底色

`remove-bg`　分离实物前景，检查透明边缘并替换为指定底色。

**使用前请核对工具与权限**

**示例请求**

> 请帮我分离实物前景，检查透明边缘并替换为指定底色。先给一版排版或制作方案，标出需要补齐的内容和预览方法。我会附上相关材料，信息不足先问我。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/remove-bg) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/remove-bg/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)

<a id="template-library"></a>

### 常用版式模板库

`template-library`　给常用海报和笔记版式标明适合的主题、尺寸和可替换区域。

**使用前请核对工具与权限**

**示例请求**

> 这是我准备好的文字、视觉素材和目标尺寸。这次的任务是给常用海报和笔记版式标明适合的主题、尺寸和可替换区域。先给一版排版或制作方案，标出需要补齐的内容和预览方法。

- **适用环境**　DeepSeek Harness · DSH-MediaOps
- **准备**　启用 DSH-MediaOps 并核对该模块的本地依赖或服务连接。账号操作需单独授权。
- **用法**　参照 DSH-MediaOps 仓库配置对应模块。先检查工具权限与处理范围，发稿、写入或调用付费服务前单独确认。
- **检查结果**　在最终显示尺寸下检查清晰度，核对文字、数字、图片比例与署名。
- **费用**　模型、生成或渲染服务可能计费。先核对按张、时长或额度的收费规则。
- **作者或维护方**　Tangwei227 · 基于 Easel
- **来源**　[Tangwei227 · DSH · Tangwei227/DSH-MediaOps](https://github.com/Tangwei227/DSH-MediaOps) · [上游目录](https://github.com/Tangwei227/DSH-MediaOps/tree/main/skills/openclaw/template-library) · [核对时的 SKILL.md（7b348bd6）](https://github.com/Tangwei227/DSH-MediaOps/blob/7b348bd6ccd36d2a2bb0963c2adad3a6357a6596/skills/openclaw/template-library/SKILL.md)
- **许可**　仓库 Apache-2.0，另见单项目录与署名　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回设计创作](#cat-design) · [返回首页](../README.md)
