# AI 与研究 · 中文技能目录

[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)

共 8 条。先选任务，按「准备」提供材料，再复制示例请求。示例可以按实际情况改写。不同客户端对技能的支持可能有差异。

「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。

[AI 与研究](#cat-research)

<a id="cat-research"></a>

## AI 与研究

[查找论文配套资源](#huggingface-papers) · [估算模型显存需求](#hf-mem) · [抽查公开数据集](#huggingface-datasets) · [搭建模型体验界面](#huggingface-gradio) · [在浏览器运行模型](#transformers-js) · [比较模型实验记录](#huggingface-trackio) · [准备模型演示空间](#huggingface-spaces) · [管理模型与数据版本](#hf-cli)

<a id="huggingface-papers"></a>

### 查找论文配套资源

`huggingface-papers`　从 Hugging Face 论文页面提取作者、关联模型和公开数据集信息。

**使用前请核对工具与权限**

**示例请求**

> 请从这三个论文页面整理研究问题、实验规模和配套模型地址，找不到数据集就注明未提供。

- **适用环境**　Hugging Face · AI 助手
- **准备**　论文链接、标识或研究主题，准备可访问的公开资料。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　用论文原文复查关键结论和版本。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/huggingface-papers) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/huggingface-papers/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="hf-mem"></a>

### 估算模型显存需求

`hf-mem`　根据模型规模、精度和硬件估算能否在目标设备上运行。

**使用前请核对工具与权限**

**示例请求**

> 根据这两份模型配置比较半精度与量化后的显存需求。写出估计依据，另列上下文长度带来的额外开销。

- **适用环境**　Hugging Face · AI 助手
- **准备**　模型标识、权重精度、上下文长度和目标设备。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　理论权重占用不等于运行峰值。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/hf-mem) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/hf-mem/SKILL.md)
- **许可**　MIT　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="huggingface-datasets"></a>

### 抽查公开数据集

`huggingface-datasets`　通过数据集查看接口读取分区、字段和小样本，避免盲目下载整个数据集。

**使用前请核对工具与权限**

**示例请求**

> 检查这个公开中文问答数据集的训练集和验证集，列字段、样本数与可用的筛选条件。每组仅看三条样例。

- **适用环境**　Hugging Face · AI 助手
- **准备**　数据集标识、目标分片和样本范围，核实数据许可。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　核对数据许可及是否存在个人信息。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/huggingface-datasets) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/huggingface-datasets/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="huggingface-gradio"></a>

### 搭建模型体验界面

`huggingface-gradio`　用 Python 为模型或处理函数制作可交互的网页输入与输出。

**使用前请核对工具与权限**

**示例请求**

> 为我现有的中文分词函数做一个本地 Gradio 演示页，能切换样例、显示词数和清空输入，不创建公开链接。

- **适用环境**　Hugging Face · AI 助手
- **准备**　Python、Gradio 和可独立调用的演示函数。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　检查空字符串与超长文本。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/huggingface-gradio) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/huggingface-gradio/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="transformers-js"></a>

### 在浏览器运行模型

`transformers-js`　在前端用 Transformers.js 加载模型执行文本或图像处理。

**使用前请核对工具与权限**

**示例请求**

> 设计一个在浏览器里做文本分类的演示，列出首次下载大小、加载进度和设备不支持加速时的处理方式。

- **适用环境**　Hugging Face · AI 助手
- **准备**　可运行 JavaScript 的环境、模型标识和目标设备。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　注明模型是否联网下载，输入有没有发往服务器。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/transformers-js) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/transformers-js/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="huggingface-trackio"></a>

### 比较模型实验记录

`huggingface-trackio`　用 Trackio 查看多个实验的训练曲线、参数和运行差异。

**使用前请核对工具与权限**

**示例请求**

> 用我提供的三次实验记录整理验证集曲线，标出最优轮次和配置差异。仅使用本地日志。

- **适用环境**　Hugging Face · AI 助手
- **准备**　Python 训练或实验脚本、Trackio 环境和指标定义。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　区分达到最佳值的轮次与最后一轮。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/huggingface-trackio) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/huggingface-trackio/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="huggingface-spaces"></a>

### 准备模型演示空间

`huggingface-spaces`　规划 Hugging Face Spaces 的运行环境、启动方式和演示所需文件。

**使用前请核对工具与权限**

**示例请求**

> 检查这个本地 Gradio 演示在 Spaces 上运行还缺什么，列出依赖、入口、资源需求和需保密的配置，不发布。

- **适用环境**　Hugging Face · AI 助手
- **准备**　目标 Space、运行环境及访问权限，确认可见范围。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　公开空间不能包含私有样本和密钥。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/huggingface-spaces) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/huggingface-spaces/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)

<a id="hf-cli"></a>

### 管理模型与数据版本

`hf-cli`　通过 Hugging Face 命令行工具定位仓库、版本和指定文件。

**使用前请核对工具与权限**

**示例请求**

> 给出只获取指定版本模型配置文件的方案，列出文件清单、缓存位置和预计大小，先不要下载权重。

- **适用环境**　Hugging Face · AI 助手
- **准备**　hf 命令行环境。涉及私有资源时需要相应授权。
- **用法**　按对应 SKILL.md 检查依赖，先用公开样例或本地副本。上传和创建资源前确认可见范围。
- **检查结果**　确认使用的是指定版本而非默认分支。
- **费用**　模型用量按所用客户端或 API 计费。远程算力、存储和推理服务可能另外收费。
- **作者或维护方**　Hugging Face
- **来源**　[Hugging Face · huggingface/skills](https://github.com/huggingface/skills) · [上游目录](https://github.com/huggingface/skills/tree/main/skills/hf-cli) · [核对时的 SKILL.md（a3699594）](https://github.com/huggingface/skills/blob/a36995947892afcd42e27f168c9d9962f54ff273/skills/hf-cli/SKILL.md)
- **许可**　Apache-2.0　·　**核对日期**　2026-12-20

[使用指南](START.md) · [返回AI 与研究](#cat-research) · [返回首页](../README.md)
