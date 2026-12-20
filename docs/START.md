# 在 Mac 上第一次用 Skill

**先看效果**　双击 `index.html` 进入[日常实用 TOP 100](TOP100.md)，先试第 1 项笔记、第 2 项横竖屏对照或第 3 项折扣试算。准备长期使用时，再看 [Mac 安装教程](INSTALL.md)。

**想试一段完整的文字练习？**　打开[六个文字练习](TRY.md)，任选一组任务与虚构素材，复制到普通 AI 对话。也可以双击 `index.html`，点「案例演练」。切到「全部技能」后，「文字先试」适合先用自己准备的文字试做，实际剪片和生成图片仍需相应工具。

一个 Skill 把反复要交代的工作步骤写在 `SKILL.md` 里。用本库原创的 [meeting-brief-zh](../skills/meeting-brief-zh/SKILL.md) 试一次，看看 AI 能否从六段对话中找出改过的交付日期，分清谁答应了做什么。

## 先试一次，无需安装

1. 打开[技能说明](../skills/meeting-brief-zh/SKILL.md)，从「从会议记录提取行动项」开始复制到末尾。
2. 在你常用的 AI 对话框里输入下面这段话，接着粘贴刚才的说明和[示例逐字稿](meeting.txt)，一起发送。先别把参考答案贴进去。

> 根据以下规则整理后面的会议记录。每条结论标注原发言编号。只在对话中返回纪要，不修改文件，也不发送消息。

3. 打开[参考纪要](meeting-result.md)对照。措辞可以不同，重点核对三件事。

- 周的安装说明初稿改到 **12 月 10 日前**，9 日是旧期限。
- 林承诺校对，完成时间待确认。
- 小夏缺席，尚未答应录视频。是否使用 GitHub Pages 也没定。

如果已经在 Codex 或 Claude Code 里打开本项目，可以跳过复制，直接发送「请读取 `skills/meeting-brief-zh/SKILL.md`，按其中规则整理 `docs/meeting.txt`，只在对话中输出纪要。」

## 经常要用时，只装到练习项目

从 GitHub 的 **Code → Download ZIP** 下载本库并解压。用解压后的副本练习，找到同时包含 `skills` 和 `docs` 的文件夹。以下两种工具任选一种。

打开 Mac 的「终端」，输入 `cd` 再按一次空格，把这个[文件夹拖进终端](https://support.apple.com/guide/terminal/drag-items-into-a-terminal-window-trml106/mac)并按回车。输入 `ls` 回车，确认能看到 `skills` 和 `docs`。下面的命令只创建项目内的目录并复制本地技能文件。若同名目录已经存在，请先检查已有内容。

### Codex

在终端粘贴并回车。

```sh
mkdir -p .agents/skills && cp -Rn skills/meeting-brief-zh .agents/skills/
```

在 Codex 中打开同一个练习文件夹，新建对话。可以直接提及技能名，命令行或 IDE 扩展还可输入 `$` 选取。若没有出现，重启 Codex 后再试。详见 [OpenAI 技能指南](https://learn.chatgpt.com/docs/build-skills)。

> $meeting-brief-zh 请整理 docs/meeting.txt，保留发言编号，只在对话中返回结果。

**移除**时只将练习文件夹下的 `.agents/skills/meeting-brief-zh` 移到废纸篓。

### Claude Code

在终端粘贴并回车。

```sh
mkdir -p .claude/skills && cp -Rn skills/meeting-brief-zh .claude/skills/
```

在这个练习文件夹里打开 Claude Code，新建会话，在 **Claude Code 输入框**中发送下面这句。详见 [Claude Code 技能指南](https://code.claude.com/docs/en/skills)。

> /meeting-brief-zh 请整理 docs/meeting.txt，保留发言编号，只在对话中返回结果。

**移除**时只将练习文件夹下的 `.claude/skills/meeting-brief-zh` 移到废纸篓。

在访达按 **⌘ ⇧ .** 显示或隐藏以点开头的目录。移除后新开会话检查。保留原始的 `skills/meeting-brief-zh`，以后还能照着练习。

## 换用其他技能之前

**第三方**说的是谁提供技能，**插件**说的是如何分发。第三方作者也可以把技能打包成插件。独立技能要连同引用的资料和脚本一起查看。插件还可能附带外部服务连接、自动触发的操作等，具体请看 [OpenAI 插件说明](https://learn.chatgpt.com/docs/plugins)或 [Claude Code 插件说明](https://code.claude.com/docs/en/plugins/overview)。

- **来源与权限**　先核对作者、许可证、脚本和读写范围。遇到要求管理员权限、上传资料或代发消息的步骤，先弄清用途，再决定是否授权。
- **费用**　本例不需要额外购买插件。模型调用可能消耗套餐额度或按量计费，第三方服务还可能单独收费。参见 [Codex 费用](https://learn.chatgpt.com/docs/pricing)和 [Claude Code 费用](https://code.claude.com/docs/en/costs)。
- **隐私**　技能保存在本机，使用在线模型时资料仍可能传给服务商。先用虚构样本，真实纪要要按所在组织的规定处理，移除人名、联系方式和密钥。别把真实记录或授权凭据提交到公开仓库。
