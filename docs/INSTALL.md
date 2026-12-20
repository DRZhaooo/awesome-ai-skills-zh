# Mac 上第一次用 AI 技能

[返回首页](../README.md) · [日常实用 TOP 100](TOP100.md) · [遇到问题](#fix)

## 先花一分钟看看效果

1. 下载本库的 ZIP 并解压。在 Finder 里打开项目文件夹，双击 `index.html`。GitHub 文件预览页只能显示网页源码。
2. 选「日常实用 TOP 100」里的第 1 张卡片，点「看效果」。展开试写区，把沥水架换成自己用过的物品。在本机就能改写草稿、复制和保存，关掉页面前记得保存修改。
3. 想试 AI 写作，点「复制任务和材料」，粘贴到已有的 AI 对话。先试虚构材料，再换成自己的事实。对照成稿检查尺寸、优点和缺点。复制任务只会试做这件事，原技能的脚本和完整规则仍要另外安装。

**本页离线演示免费**。本库的样片、试写和算式都能断网用，不需要账号。AI 对话受所选产品的额度限制，可先看 [ChatGPT 免费方案说明](https://help.openai.com/en/articles/9275245-chatgpt-free-tier-faq)。生成视频、调用外部服务或自动发布可能另外计费。遇到付费提示可以停下，先用本地示例。

<a id="mac"></a>
## 想反复使用同一套规则，再安装一个

技能通常是包含 `SKILL.md` 的文件夹。Mac 上解压得到的文件夹可以用 Finder 浏览。这里用**已经装好并能正常对话**的 Codex 或 Claude Code，在新建的练习项目里试。只用网页聊天时，做完上面的练习即可。

### 1　取得完整目录

先选「安装教程」，点「读原文」看作者、用途和文件权限。再点「下载仓库 ZIP」获取[指定版本的完整源代码快照](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)。解压后，从第一层项目文件夹往下找卡片列出的相对路径。例如第 1 项的目录是

```text
skills/xiaohongshu/02-creation/xiaohongshu-note-writer/
```

整个复制最后一级文件夹，里面应有 `SKILL.md`，随附的 `scripts`、`references`、`assets` 等一并保留。原作者可能还引用上一级目录里的共享文件，卡片会单列已识别的路径。第 7 项「中文会议纪要」由本库提供，直接复制 `skills/meeting-brief-zh` 就行。

### 2　在 Mac 建一个试用项目

1. Finder 打开「文稿」，按 **⇧⌘N** 新建一个空文件夹，取名 `技能试用`。用 Codex 或 Claude Code 打开这个项目。
2. 按 **⌘空格** 搜索并打开「终端」。输入 `cd `，注意 d 后有一个空格。把「技能试用」文件夹拖到终端窗口，按回车。输入 `pwd` 核实路径末尾是「技能试用」。
3. 只选择下表里自己使用的工具，复制该行的建目录命令，粘贴到终端，按回车。这个命令只在当前项目内创建文件夹。回到 Finder，按 **⇧⌘.** 显示以点开头的目录。

| 工具与官方说明 | 建目录命令 | 把刚才复制的文件夹放在 | 对话中调用 |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `mkdir -p .agents/skills` | `.agents/skills/` | `$xiaohongshu-note-writer` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `mkdir -p .claude/skills` | `.claude/skills/` | `/xiaohongshu-note-writer` |

以 Codex 为例，检查文件最终处于 `技能试用/.agents/skills/xiaohongshu-note-writer/SKILL.md`。不要把压缩包或整座仓库放进去。遇到同名目录，先保留旧版，换一个空项目试。

**带共享文件的情况**。第 3 项的原文同时引用 `../references/output-standard.md` 和 `../scripts/promo_impact.py`。从相同版本快照取出这两个文件，保留相对位置。以 Codex 为例，目录应为

```text
技能试用/.agents/skills/
├── promo-discount-impact-review-ecommerce/
│   └── SKILL.md
├── references/
│   └── output-standard.md
└── scripts/
    └── promo_impact.py
```

未知脚本先读代码和依赖。先用网页计算器或要求只输出文字，确认有必要再授权执行。真实订单、密码、密钥和含个人信息的截图请勿用作练习材料。

### 3　确认能用

在刚才的项目开一个新会话。输入 `$` 或 `/` 选择技能，后面接卡片里的任务和材料。以 Codex 为例，可以发

> $xiaohongshu-note-writer 请只输出一篇150字内的体验笔记，不发布、不运行脚本。我的台面宽42厘米，沥水架展开36厘米，收起厚4厘米，放盘子时容易碰倒杯子。

先确认会话中选中了对应的技能，再检查成稿有没有保留尺寸和缺点。只看到类似文字，无法证明已加载技能。部分作者针对特定客户端、工具和授权编写规则，跨助手安装成功后仍可能缺依赖。用完把刚复制的技能目录移出练习项目即可，保留其他项目仍会用到的共享文件。

<a id="files"></a>
## 实际剪一段视频

打开[横版原片](samples/lime.mp4)和[截出的 6 秒](samples/trim.mp4)，再比较[竖屏结果](samples/vertical.mp4)、[第 9.5 秒封面](samples/cover.jpg)和[字幕文件](samples/lime.srt)。[调整前](samples/mix-before.wav)与[调整后](samples/mix-after.wav)是另一组独立的合成音轨。音量调低后听第 1 秒和第 4 秒。这里用 [FFmpeg 的侧链压缩](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress)让高音出现时伴奏自动变轻。

想在 Mac 自己剪出结果，先在终端运行 `ffmpeg -version`。若提示找不到命令，已安装 Homebrew 的用户可按 [Homebrew 公式页](https://formulae.brew.sh/formula/ffmpeg)执行 `brew install ffmpeg`。其他用户可查看 [FFmpeg 下载页](https://ffmpeg.org/download.html)，也可以在已有剪辑软件中将入点设为 3 秒、出点设为 9 秒，导出新文件。

和前面一样，输入 `cd `，拖入项目内的 `docs/samples` 文件夹并回车。以下三行任选一行，分别用于截取、裁成竖屏、截取封面。使用自带示例的文件名与尺寸，`-n` 会在输出文件已存在时停止。

```sh
ffmpeg -n -ss 3 -i lime.mp4 -t 6 -an -pix_fmt yuv420p my-cut.mp4
ffmpeg -n -i lime.mp4 -vf "crop=304:540:328:0,scale=360:640,setsar=1" -an -pix_fmt yuv420p my-vertical.mp4
ffmpeg -n -ss 9.5 -i lime.mp4 -frames:v 1 -q:v 2 my-cover.jpg
```

打开新文件检查。短片应为 6 秒，竖屏应为 360×640、保留 12 秒，封面应能看见青柠。示例没有原声，换成真人视频时如果要保留声音，请去掉 `-an`。

<a id="fix"></a>
## 卡住了先查这三处

- **找不到技能**　确认当前打开的是「技能试用」，显示隐藏文件，检查有没有复制成两层同名文件夹，文件名是 `SKILL.md`。关闭并重新打开客户端再试。
- **提示少了脚本、工具或账号**　回看卡片「安装教程」与同版本原文。不要盲目执行脚本。先让助手只给出剪辑时间表、手算过程或文案。
- **浏览器没有播放画面**　用卡片的下载链接，或从解压后的 `docs/samples` 用本机播放器打开。字幕文件需搭配支持外挂 SRT 的播放器，浏览器内也可直接看同步字幕。
