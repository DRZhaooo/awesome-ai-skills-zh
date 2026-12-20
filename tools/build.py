#!/usr/bin/env python3
"""从清单与练习素材离线生成 README、中文目录和可独立打开的网页。"""

import argparse
import base64
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
DATA = "data/skills.json"
CATEGORIES = {
    "自媒体": "media",
    "视频音频": "video",
    "电商运营": "commerce",
    "商品图片": "product-images",
    "剧本分镜": "screenplay",
    "写作营销": "writing",
    "设计创作": "design",
    "办公文档": "office",
    "知识整理": "knowledge",
    "数据分析": "data",
    "协作效率": "team",
    "产品项目": "product",
    "开发测试": "dev",
    "AI 与研究": "research",
    "技能管理": "skills",
}
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
CHINESE = ("title", "summary", "prompt", "needs", "caution", "setup", "cost")
FIELDS = CHINESE + ("name", "id", "category", "repo", "path", "source", "platform",
                    "author", "license", "revision", "checked")
DEMOS = {"meeting-brief-zh", "json-canvas", "explore-data"}
ASSETS = {
    "meeting": "docs/meeting.txt",
    "result": "docs/meeting-result.md",
    "skill": "skills/meeting-brief-zh/SKILL.md",
    "canvas": "docs/writing.canvas",
    "csv": "docs/signups.csv",
}
TEMPLATE = "site/template.html"
MARKER = "@@PAYLOAD@@"


def read(path):
    return (ROOT / path).read_bytes().decode("utf-8")


def unique_fields(pairs):
    """拒绝会被 JSON 解析器静默覆盖的同名字段。"""
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError(f"同一对象中重复定义了 {key}")
        record[key] = value
    return record


def registry():
    sources, descriptions = {}, {}
    entries = json.loads(read("data/sources.json"), object_pairs_hook=unique_fields)
    for repo, entry in entries.items():
        if repo != "local" and not re.fullmatch(r"[a-zA-Z0-9_][\w.-]*/[a-zA-Z0-9_][\w.-]*", repo, re.ASCII):
            raise ValueError("仓库名不合法")
        paths = entry["patterns"]
        if not paths or any(not re.fullmatch(r"(?:(?:[\w-]+|\.cursor)/)*NAME", pat, re.ASCII) for pat in paths):
            raise ValueError(f"{repo} 目录模式不合法")
        if not entry["name"] or not entry["about"]:
            raise ValueError(f"{repo} 的来源名称或简介缺失")
        pattern = "(?:" + "|".join(re.escape(pat) for pat in paths) + ")"
        sources[repo] = entry["name"], pattern
        descriptions[repo] = entry["about"]
    return sources, descriptions


SOURCES, DESCRIPTIONS = registry()


def validate(items):
    if not isinstance(items, list) or not items:
        raise ValueError(f"{DATA} 应为非空数组")
    ids, locations, demos = set(), set(), set()
    revisions = {}
    for index, item in enumerate(items, 1):
        if not isinstance(item, dict):
            raise ValueError(f"第 {index} 条应为对象")
        label = f"第 {index} 条（{item.get('id', '?')}）"

        def require(ok, message):
            if not ok:
                raise ValueError(f"{label} {message}")

        extra = set(item) - set(FIELDS) - {"demo", "textTrial"}
        require(not extra, f"未知字段 {sorted(extra)}")
        for field in FIELDS:
            value = item.get(field)
            require(isinstance(value, str), f"缺少 {field} 或类型错误，应为字符串")
            require(value == value.strip() and (value or field == "revision"),
                    f"{field} 为空或首尾有空白")
            require(len(value.splitlines()) <= 1 and "\0" not in value,
                    f"{field} 请使用单行文本")
            if field in CHINESE:
                require(re.search(r"[\u3400-\u9fff]", value), f"{field} 需写中文")

        key, repo, path = item["id"], item["repo"], item["path"]
        require(len(key) <= 64 and re.fullmatch(NAME, key), "id 格式错误")
        require(key not in ids, "id 重复")
        require(key not in {"cat-" + c for c in CATEGORIES.values()}, "id 与分类锚点冲突")
        require(item["category"] in CATEGORIES, "分类不在 CATEGORIES 中")
        require(repo in SOURCES, "repo 未登记，请先核对来源")
        source, pattern = SOURCES[repo]
        require(repo in DESCRIPTIONS, "缺少来源简介")
        require(revisions.setdefault(repo, item["revision"]) == item["revision"],
                "同一仓库需要使用一致的核对版本")
        require(item["source"] == source, "source 与仓库不匹配")
        require(re.fullmatch(pattern.replace("NAME", NAME), path), "技能目录 path 不合法")
        require((repo, path) not in locations, "同一个技能目录重复收录")
        ids.add(key)
        locations.add((repo, path))
        require(isinstance(item.get("demo", False), bool), "demo 需用布尔值")
        require(isinstance(item.get("textTrial"), bool), "textTrial 需用布尔值")
        require(re.fullmatch(r"[A-Za-z0-9 _-]+", item["name"]), "name 不符合上游名称格式")
        if item.get("demo"):
            demos.add(key)

        try:
            day = date.fromisoformat(item["checked"])
        except ValueError:
            raise ValueError(f"{label} checked 应为真实日期 YYYY-MM-DD") from None
        require(day.isoformat() == item["checked"] and day <= date.today(),
                "checked 需用 YYYY-MM-DD，不可晚于今天")
        if repo == "local":
            require(path == f"skills/{key}" and item["revision"] == "",
                    "原创技能的目录名须等于 id，revision 应留空")
            file = ROOT / path / "SKILL.md"
            require(file.is_file() and file.resolve() == file, "本地 SKILL.md 缺失或路径异常")
            require(f"name: {key}" in read(file).splitlines(), "SKILL.md 中的 name 与 id 不符")
        else:
            require(re.fullmatch("[0-9a-f]{40}", item["revision"]),
                    "revision 应为 40 位小写十六进制提交号")
    if demos != DEMOS:
        raise ValueError(f"演练条目应为 {', '.join(sorted(DEMOS))}")


def md(text):
    """字段为纯文本，避免用户提供的括号、表格分隔符等改变文档结构。"""
    return re.sub(r"([\\\[\]`*_~|])", r"\\\1", escape(text, quote=False))


def group(items):
    for category, slug in CATEGORIES.items():
        entries = [i for i in items if i["category"] == category]
        if entries:
            yield category, "cat-" + slug, entries


def entry_link(item, prefix=""):
    return f"[{md(item['title'])}]({prefix}#{item['id']})"


def chapter(item):
    return "CATALOG-" + CATEGORIES[item["category"]] + ".md"


def readme(items):
    groups = list(group(items))
    repos = sorted({i["repo"] for i in items} - {"local"})
    local = sum(i["repo"] == "local" for i in items)
    table = []
    for category, anchor, entries in groups:
        links = " · ".join(entry_link(i, "docs/CATALOG.md") for i in entries[:3])
        table.append(f"| [{category}](docs/CATALOG.md#{anchor}) | {len(entries)} | {links} |")
    directory = "\n".join(table)
    return f"""# Awesome AI Skills 中文库

**[在线体验](https://drzhaooo.github.io/awesome-ai-skills-zh/)** · [浏览全部技能](https://drzhaooo.github.io/awesome-ai-skills-zh/#all) · [下载离线版 ZIP](https://github.com/DRZhaooo/awesome-ai-skills-zh/archive/refs/heads/main.zip)

按任务查找公开的 AI 技能。每条都配有中文用法、示例请求、使用条件和检查方法，第三方条目能直接找到作者的技能目录与固定版本。

**{len(items)-local} 个第三方技能 · {len(repos)} 个来源仓库 · {len(groups)} 类任务 · {local} 个原创练习技能**

## [日常实用 TOP 100](docs/TOP100.md)

先看效果，再选要装的技能。解压本库，在 Mac 双击 `index.html` 即可离线试写、试听、试算。100 项都配好材料、中文提问、参考结果与安装路径。

- [写一篇小红书体验笔记](docs/TOP100.md#xiaohongshu-note-writer)　改标题、补进使用细节，保存成稿。
- [横屏视频裁成竖屏](docs/TOP100.md#vertical-shorts)　对照[原片](docs/samples/lime.mp4)和[竖屏版](docs/samples/vertical.mp4)，看看两侧少了什么。
- [促销多卖了，赚得更多吗](docs/TOP100.md#promo-discount-impact-review-ecommerce)　试改成交价、销量与广告费，算出追平平日所需的销量。

[Mac 安装教程](docs/INSTALL.md) · [按任务浏览](docs/CATALOG.md) · [按来源浏览](docs/SOURCES.md) · [六个新手练习](docs/TRY.md) · [第一次使用](docs/START.md) · [文件练习](docs/CASES.md) · [参与贡献](CONTRIBUTING.md)

![中文技能库的离线网页预览](docs/preview.png)

## 新手可以直接试

[打开六份带材料与参考答案的练习](docs/TRY.md)。任选一段复制到 AI 对话，就可以试写小红书笔记、剪辑时间表或退货分析，不需要提供自己的数据。

网页中有 **{sum(i["textTrial"] for i in items)} 项** 标了「文字先试」。可以在普通 AI 对话里用文字模拟核心任务。实际编辑文件、读取后台或生成视频仍需要相应工具与授权。

## 可以从这几件事开始

- **做一篇中文图文**　[整理素材](docs/CATALOG.md#baoyu-url-to-markdown) → [精简文案](docs/CATALOG.md#copy-editing) → [小红书卡片](docs/CATALOG.md#baoyu-xhs-images) 或 [公众号排版](docs/CATALOG.md#baoyu-markdown-to-html)
- **剪一段采访**　[粗剪](docs/CATALOG.md#adobe-edit-quick-cut) → [制作字幕](docs/CATALOG.md#remotion-captions) → [导出成片](docs/CATALOG.md#remotion-render)
- **经营小店**　[详情页草图](docs/CATALOG.md#ecommerce-content-wireframe) → [淘宝长图](docs/CATALOG.md#taobao-detail-long-image) → [退货复盘](docs/CATALOG.md#returns-reason-miner-ecommerce)
- **维护开源项目**　[梳理需求](docs/CATALOG.md#brainstorming) → [编写计划](docs/CATALOG.md#writing-plans) → [提交前验证](docs/CATALOG.md#verification-before-completion)

这些是可以分别查阅的步骤。跨工具使用时需要自己传递材料或工程文件。

## 第一次用，先试一段会议记录

会上，周把交稿日期从 9 日改到 10 日。林提议请缺席的小夏录视频。哪一天该写进纪要？谁真正答应了接任务？

技能把处理步骤写进 `SKILL.md`，有些还带脚本和参考资料。本库的原创技能 [中文会议纪要](skills/meeting-brief-zh/SKILL.md) 只用文字规则，要求助手逐条标出发言编号。

**直接在对话框试**　按 [Mac 入门指南](docs/START.md) 把技能说明和[虚构的会议记录](docs/meeting.txt)粘进普通 AI 对话，不用安装技能。

**已经下载本库**　用能读取本地文件的 AI 助手打开项目文件夹，发送这段话。

> 请读取 `skills/meeting-brief-zh/SKILL.md`，按其中规则整理 `docs/meeting.txt`。只在对话中给出纪要，注明每条决定和行动项的发言编号。

完成后对照[参考纪要](docs/meeting-result.md)，检查它有没有把缺席的人写成负责人。

## 在哪里用

- **在 GitHub 上看**　直接点下面的技能名。每条都有中文示例、适用环境、费用提示、检查方法和来源。
- **在电脑上看**　点仓库文件列表上方的 **Code → Download ZIP**，解压后双击 `index.html`。网页支持搜索、按来源筛选和收藏。点「我的收藏 → 导出收藏」可保存一份带原文链接的 Markdown 清单。在 GitHub 上打开这个文件会看到网页源码。[GitHub 下载指南](https://docs.github.com/zh/repositories/working-with-files/using-files/downloading-files-from-github)
- **实际使用技能**　离线网页可以查阅和复制示例。执行任务还需要相应的 AI 助手，部分技能还要连接外部服务。首次尝试请用练习数据，核对脚本、权限和收费方式后再安装。

## 按任务找技能

| 分类 | 条目数 | 示例（点分类看全部条目） |
| --- | ---: | --- |
{directory}

## 三项练习各查一处容易出错的细节

| 任务 | 练习材料 | 重点核对 |
| --- | --- | --- |
| [整理中文会议](docs/CATALOG.md#meeting-brief-zh) | [会议原文](docs/meeting.txt) · [参考纪要](docs/meeting-result.md) | 旧期限有没有被替换？提议有没有被误记成承诺？ |
| [绘制写作流程](docs/CATALOG.md#json-canvas) | [可编辑的画布](docs/writing.canvas) | 校对未通过时，箭头能否回到初稿？ |
| [检查报名表](docs/CATALOG.md#explore-data) | [示例 CSV](docs/signups.csv) | 两行报名号相同，可以直接删掉一行吗？ |

[查看三个案例的操作步骤与核对方法](docs/CASES.md)

## 来源与许可

[按仓库查看收录数、简介和版本](docs/SOURCES.md)。本库只整合中文用法和来源链接，第三方技能及其脚本由原作者维护，未打包进本项目。

[完整目录](docs/CATALOG.md)记录了各条目的核对日期与版本快照。日期表示查阅资料的时间，不代表每个技能都已安装或实测。上游内容、客户端支持和价格可能变化。

本项目的 [MIT 许可证](LICENSE) 仅覆盖本库原创内容。第三方技能、脚本和素材适用各自的许可或服务条款。遇到许可不明确的项目，请先向作者核实再复制或分发。

发现错链、许可变更或遗漏的使用条件？欢迎[提交更正或推荐新技能](CONTRIBUTING.md)。目录数据保存在 [skills.json](data/skills.json)。维护者可以[批量核对来源](CONTRIBUTING.md#source-check)，找出新增的技能和发生变动的说明。
"""


def origins(item):
    path, repo = item["path"], item["repo"]
    if repo == "local":
        return f"[本库原创技能](../{path}/SKILL.md) · [本库许可](../LICENSE)"
    url = f"https://github.com/{repo}"
    sha = item["revision"]
    return (f"[{md(item['source'])} · {repo}]({url}) · [上游目录]({url}/tree/main/{path}) · "
            f"[核对时的 SKILL.md（{sha[:8]}）]({url}/blob/{sha}/{path}/SKILL.md)")


def catalog(items, trials):
    groups = list(group(items))
    nav = " · ".join(f"[{cat}](#{anchor})" for cat, anchor, _ in groups)
    parts = [
        f"# {items[0]['category']} · 中文技能目录",
        "[回到首页](../README.md) · [全部分类](CATALOG.md) · [按来源浏览](SOURCES.md) · [入门指南](START.md) · [练习与参考](CASES.md)",
        f"共 {len(items)} 条。先选任务，按「准备」提供材料，再复制示例请求。"
        "示例可以按实际情况改写。不同客户端对技能的支持可能有差异。",
        "「上游目录」可查看当前脚本和资料。「核对时的 SKILL.md」固定到具体提交，方便比对变化。"
        "许可标签仅供定位，复用前请查阅技能目录、所属插件或仓库中的许可原文。",
        nav,
    ]
    for category, anchor, entries in groups:
        parts.append(f'<a id="{anchor}"></a>\n\n## {category}')
        parts.append(" · ".join(entry_link(i) for i in entries))
        for item in entries:
            d = {k: md(v) for k, v in item.items() if isinstance(v, str)}
            parts.extend([
                f'<a id="{d["id"]}"></a>\n\n### {d["title"]}',
                f'`{d["name"]}`　{d["summary"]}',
                ("[带材料的文字练习](TRY.md#" + item["id"] + ")　" if item["id"] in trials else "") +
                ("**文字先试**　可在普通对话中用样例模拟。使用原技能请查看下方环境要求。" if item["textTrial"] else "**使用前请核对工具与权限**"),
                f'**示例请求**\n\n> {d["prompt"]}',
                f'- **适用环境**　{d["platform"]}\n'
                f'- **准备**　{d["needs"]}\n'
                f'- **用法**　{d["setup"]}\n'
                f'- **检查结果**　{d["caution"]}\n'
                f'- **费用**　{d["cost"]}\n'
                f'- **作者或维护方**　{d["author"]}\n'
                f'- **来源**　{origins(item)}\n'
                f'- **许可**　{d["license"]}　·　**核对日期**　{d["checked"]}',
                ("[查看练习](CASES.md) · " if item.get("demo") else "") +
                f"[使用指南](START.md) · [返回{category}](#{anchor}) · [返回首页](../README.md)",
            ])
    return "\n\n".join(parts) + "\n"


def source_list(items):
    repos = sorted({i["repo"] for i in items} - {"local"})
    groups = {r: [i for i in items if i["repo"] == r] for r in repos}
    total = sum(map(len, groups.values()))
    lines = [
        "# 这些技能来自哪里？",
        "[回到首页](../README.md) · [按任务浏览](CATALOG.md) · [推荐或更正条目](../CONTRIBUTING.md)",
        f"从 {len(repos)} 个公开仓库中选出 {total} 个技能。按收录量排列，同一目录只计一次。"
        "数量表示本库选取的条目数，和 GitHub 星数、使用人数或实测排名无关。",
        "优先选择有原始说明、任务明确且结果可以检查的条目。"
        "目录中的中文简介和示例由本库编写，技能本体保留在上游。"
        "已核对说明与路径，未逐一安装运行。仓库归属和插件署名可能不同，详情中会分别列出。",
        "| 上游仓库 | 本库收录 | 常见任务 | 核对版本 |",
        "| --- | ---: | --- | --- |",
    ]
    order = sorted(groups, key=lambda r: (-len(groups[r]), r.lower()))
    for repo in order:
        entries = groups[repo]
        url = f"https://github.com/{repo}"
        sha = entries[0]["revision"]
        lines.append(f"| [{repo}]({url}) | [{len(entries)} 项](#repo-{repo.replace('/', '-').lower()}) "
                     f"| {md(DESCRIPTIONS[repo])} | [{sha[:8]}]({url}/tree/{sha}) |")
    for repo in order:
        entries = groups[repo]
        slug = repo.replace("/", "-").lower()
        lines.extend(["", f'<a id="repo-{slug}"></a>', "", f"## {repo}", ""])
        for category, _, rows in group(entries):
            examples = " · ".join(entry_link(e, "CATALOG.md") for e in rows)
            lines.extend([f"**{category}**　{examples}", ""])
    lines.append("## 本库原创")
    lines.extend(["", " · ".join(entry_link(i, "CATALOG.md") for i in items if i["repo"] == "local")])
    return "\n".join(lines) + "\n"


def catalog_index(items):
    parts = ["# 按任务找技能", "[首页](../README.md) · [六个新手练习](TRY.md) · [全部来源](SOURCES.md)",
             "点分类查看整组任务，点中文标题查看准备条件、示例、检查方法和原始文件。",
             " · ".join(f"[{cat}](#{anchor})" for cat, anchor, _ in group(items))]
    for cat, anchor, entries in group(items):
        file = chapter(entries[0])
        parts.append(f'<a id="{anchor}"></a>\n\n## [{cat} · {len(entries)} 项]({file})')
        for start in range(0, len(entries), 8):
            parts.append(" · ".join(f'<a id="{i["id"]}"></a>' + entry_link(i, file)
                                    for i in entries[start:start+8]))
    return "\n\n".join(parts) + "\n"


def exercises(items, trials):
    lookup = {x["id"]: x for x in items if x["textTrial"]}
    parts = ["# 六个新手练习", "[首页](../README.md) · [按任务浏览](CATALOG.md) · [文件练习](CASES.md)",
             "下面的素材均为虚构。复制任意一组引用文字给 AI，再对照检查要点。"
             "练习只模拟任务，无需安装技能或提供真实账号数据。"]
    for key, example in trials.items():
        if key not in lookup or len(example) != 3 or not all(isinstance(x, str) and x.strip() for x in example):
            raise ValueError(f"练习数据有误 {key}")
        s = lookup[key]
        material, question, check = map(md, example)
        parts.extend([f'<a id="{key}"></a>\n\n## {md(s["title"])}',
                      f"> {question}\n>\n> 练习材料（虚构）　{material}",
                      f"**核对要点**　{check}",
                      f"[查看对应技能和来源]({chapter(s)}#{key})"])
    return "\n\n".join(parts) + "\n"


MEDIA = {
    "vertical": ("lime.mp4", "vertical.mp4"),
    "trim": ("lime.mp4", "trim.mp4"),
    "cover": ("lime.mp4", "cover.jpg"),
    "subs": ("lime.mp4", "lime.srt"),
    "mix": ("mix-before.wav", "mix-after.wav"),
}
MIME = {"mp4": "video/mp4", "wav": "audio/wav", "jpg": "image/jpeg", "srt": "application/x-subrip"}
CALCULATORS = {"promo", "margin", "stock", "shipping", "duration", "silence", "pricing", "beat", "saves", "repeat", "funnel"}
NOTE_ID = "xiaohongshu-note-writer"


def load_top(items):
    top = json.loads(read("data/top100.json"), object_pairs_hook=unique_fields)
    selected = {i["id"]: i for i in items}
    if len(top) != 100 or len({x["id"] for x in top}) != 100:
        raise ValueError("精选需要恰好 100 个不同的技能")
    if {t["calculator"] for t in top if t["calculator"]} != CALCULATORS or \
            {t["preview"] for t in top if t["preview"]} != set(MEDIA):
        raise ValueError("请核对演示类型和本地计算器")
    for x in top:
        k = x["id"]
        if k not in selected or selected[k]["name"] != selected[k]["path"].split("/")[-1]:
            raise ValueError(f"{k} 未收录或目录与技能名不匹配")
        for fld in ("material", "task", "output", "note"):
            if not isinstance(x[fld], str) or not x[fld].strip():
                raise ValueError(f"{k} 缺少 {fld}")
        for p in x["shared"] + x["scripts"]:
            if not re.fullmatch(r"(?:\.\./)?(?:scripts|references)/[\w-]+\.(?:md|py|js|sh)", p):
                raise ValueError(f"{k} 配套路径无效")
    return top


def sample_assets():
    assets = {}
    for name in sorted({n for names in MEDIA.values() for n in names}):
        path = ROOT / "docs" / "samples" / name
        raw = path.read_bytes()
        if not raw or path.is_symlink():
            raise ValueError("缺少样片 " + name)
        mime = MIME[name.split(".")[-1]]
        assets[name] = "data:" + mime + ";base64," + base64.b64encode(raw).decode("ascii")
    return assets


def top_guide(items, top):
    by_id = {s["id"]: s for s in items}
    cards, index_rows = [], []
    for n, row in enumerate(top, 1):
        k = row["id"]
        s = by_id[k]
        title, name, path = md(s["title"]), s["name"], s["path"]
        preview = row["preview"]
        kind = "效果文件" if preview else "可改数字" if row["calculator"] else "可试写" if k == NOTE_ID else "参考输出"
        index_rows.append(f"| {n:02} | [{title}](#{k}) | {s['category']} | {kind} |")
        if s["repo"] == "local":
            origin = f"[本库原创](../{path}/SKILL.md)"
        else:
            url, rev = "https://github.com/" + s["repo"], s["revision"]
            origin = (f"[{md(s['author'])} 的原文]({url}/blob/{rev}/{path}/SKILL.md) · "
                      f"[下载固定版本仓库 ZIP]({url}/archive/{rev}.zip)")
        lines = [f'<a id="{k}"></a>', f"## {n:02}　{title}",
                 f"{s['category']} · {origin} · [技能详情]({chapter(s)}#{k}) · [返回选单](#menu)",
                 "**材料**　" + md(row["material"]), "**试着问**　" + md(row["task"])]
        if preview:
            a, b = MEDIA[preview]
            lines.append(f"**本地制作**　[原始素材](samples/{a}) · [效果文件](samples/{b}) · [操作方法](INSTALL.md#files)")
        elif kind != "参考输出":
            lines.append(f"**{kind}**　离线打开项目里的 `index.html`，在 TOP 100 里搜「{title}」，点「看效果」。")
        lines += [("**演示说明**　" if preview else "**参考输出**　") + md(row["output"]).replace("\n", "  \n"),
                  "**使用条件**　" + md(row["note"]), "**自查**　" + md(s["caution"]),
                  f"**[安装教程](INSTALL.md#mac)**　取出 `{path}/`。在 Codex 项目放到 `.agents/skills/{name}/`，"
                  f"用 `${name}` 调用。Claude Code 放到 `.claude/skills/{name}/`，用 `/{name}` 调用。"]
        if row["shared"]:
            lines.append("同时保留相对路径　" + "、".join("`"+p+"`" for p in row["shared"]) + "。")
        if row["scripts"]:
            lines.append("随目录附带的脚本　" + "、".join("`"+p+"`" for p in row["scripts"]) + "。先阅读再决定是否运行。")
        cards += lines
    return "\n\n".join([
        "# 日常实用 TOP 100", "[在线体验](https://drzhaooo.github.io/awesome-ai-skills-zh/) · [首页](../README.md) · [Mac 安装教程](INSTALL.md) · [完整技能库](CATALOG.md)",
        "先看任务能不能用已有材料做、结果好不好核对、能不能低成本试一次。顺序按入门推荐排列，与下载量和 GitHub 星数无关。"
        "精选包含 99 个来自 10 个公开仓库的技能和 1 个本库原创练习。",
        "本库使用虚构材料独立编写中文参考输出，样片和互动工具由本库制作。已核对原文与目录，未逐项安装或测评原技能。"
        "本地样片、计算器和试写可免费使用。调用模型、生成素材或访问外部平台需按各服务的账号与额度规则使用。",
        '<a id="menu"></a>', "## 按任务选择",
        "| 顺序 | 任务 | 分类 | 离线网页 |\n| --- | --- | --- | --- |\n" + "\n".join(index_rows),
        *cards]) + "\n"



def website(items, trials, top):
    template = read(TEMPLATE)
    if template.count(MARKER) != 1:
        raise ValueError(f"{TEMPLATE} 必须且只能包含一个 {MARKER}")
    data = {"topRows": top, "samples": sample_assets(), "items": items, "trials": trials,
             "categories": list(CATEGORIES), "descriptions": DESCRIPTIONS}
    for key, path in ASSETS.items():
        data[key] = read(path)
        if not data[key].strip():
            raise ValueError(f"{path} 为空")
    json.loads(data["canvas"], object_pairs_hook=unique_fields)
    # 即使素材中有 </script>，浏览器也不能提前结束脚本。解析后保留原文。
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    payload = payload.translate({ord(c): f"\\u{ord(c):04x}" for c in "<>&\u2028\u2029"})
    return template.replace(MARKER, payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="校验数据与已生成文件，不写入磁盘")
    args = parser.parse_args()
    items = json.loads(read(DATA), object_pairs_hook=unique_fields)
    validate(items)
    top = load_top(items)
    trials = json.loads(read("data/trials.json"), object_pairs_hook=unique_fields)
    pages = {entry["id"]: chapter(entry) for entry in items}
    def direct_links(text):
        return re.sub(r"CATALOG\.md#([a-z0-9-]+)", lambda m: pages.get(m[1], "CATALOG.md") + "#" + m[1], text)
    files = {"docs/TOP100.md": top_guide(items, top),
             "README.md": direct_links(readme(items)), "docs/CATALOG.md": catalog_index(items),
             "docs/SOURCES.md": direct_links(source_list(items)), "docs/TRY.md": exercises(items, trials)}
    for _, _, entries in group(items):
        files["docs/" + chapter(entries[0])] = catalog(entries, trials)
    missing = [path for path in (TEMPLATE, ASSETS["csv"]) if not (ROOT / path).is_file()]
    if missing:
        print("网页素材尚未就绪，跳过 index.html。缺少 " + "、".join(missing), file=sys.stderr)
    else:
        files["index.html"] = website(items, trials, top)

    stale = []
    for name, content in files.items():
        target = ROOT / name
        if target.resolve() != target:
            raise ValueError(f"拒绝写入符号链接 {name}")
        if target.is_file() and read(name) == content:
            continue
        if args.check:
            stale.append(name)
        else:
            target.write_bytes(content.encode("utf-8"))
            print(f"已生成 {name}")
    if stale:
        raise ValueError("文件缺失或过期，请运行 python3 tools/build.py 更新 " + "、".join(stale))
    if args.check and missing:
        raise ValueError("素材不全，无法校验离线网页")
    print(f"校验通过，共 {len(items)} 条技能，精选 {len(top)} 项，{len(files)} 个生成文件。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(f"构建失败。{error}", file=sys.stderr)
        sys.exit(1)

