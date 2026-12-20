#!/usr/bin/env python3
"""本地统计收录来源。加 --live 可只读比较 GitHub 目录，不安装或运行任何技能。"""

import argparse
import json
import re
import sys
from urllib.request import Request, urlopen

from build import DATA, NAME, SOURCES, read, unique_fields, validate


def fetch(repo, ref):
    """只请求 GitHub 的文件树元数据，不获取文件内容或读取用户凭据。"""
    if repo not in SOURCES or repo == "local" or not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise ValueError("未登记的仓库")
    if not re.fullmatch(r"main|[0-9a-f]{40}", ref):
        raise ValueError("无效版本")
    url = f"https://api.github.com/repos/{repo}/git/trees/{ref}?recursive=1"
    request = Request(url, headers={"User-Agent": "awesome-ai-skills-zh-source-check",
                                    "Accept": "application/vnd.github+json"})
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def skill_files(repo, tree):
    if not isinstance(tree, dict) or tree.get("truncated") is not False or not isinstance(tree.get("tree"), list):
        raise ValueError("GitHub 目录不完整，已跳过比较")
    pattern = re.compile(SOURCES[repo][1].replace("NAME", NAME) + r"/SKILL\.md")
    files = {}
    for node in tree["tree"]:
        path = node.get("path", "")
        if node.get("type") == "blob" and node.get("mode") in {"100644", "100755"} and pattern.fullmatch(path):
            sha = node.get("sha")
            if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}", sha):
                raise ValueError("缺少文件版本")
            files[path] = sha
    return files


def compare(tracked, before, now):
    """区分已收录条目和新出现的候选，避免把以前未选的条目算作本次新增。"""
    common = tracked & before.keys() & now.keys()
    return {
        "固定版本缺失": sorted(tracked - before.keys()),
        "当前目录缺失": sorted(tracked - now.keys()),
        "收录说明有变": sorted(p for p in common if before[p] != now[p]),
        "新增候选": sorted(now.keys() - before.keys() - tracked),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", choices=sorted(set(SOURCES) - {"local"}), help="只检查指定仓库")
    parser.add_argument("--live", action="store_true", help="联网比较核对版本与 main 分支的 SKILL.md")
    args = parser.parse_args()
    items = json.loads(read(DATA), object_pairs_hook=unique_fields)
    validate(items)
    repos = {}
    for item in items:
        repo = item["repo"]
        if repo != "local" and (not args.repo or repo == args.repo):
            repos.setdefault(repo, []).append(item)
    failed = False
    print(f"共 {len(repos)} 个来源仓库，收录 {sum(map(len, repos.values()))} 个第三方技能。")
    for repo, rows in sorted(repos.items()):
        rev = rows[0]["revision"]
        print(f"{repo}　{len(rows)} 项　{rev[:8]}", flush=True)
        if not args.live:
            continue
        try:
            before = skill_files(repo, fetch(repo, rev))
            now = skill_files(repo, fetch(repo, "main"))
            tracked = {r["path"] + "/SKILL.md" for r in rows}
            changes = compare(tracked, before, now)
            if changes["固定版本缺失"] or changes["当前目录缺失"]:
                failed = True
            if not any(changes.values()):
                print("  未发现收录说明变动或新增候选。")
            for kind, paths in changes.items():
                for path in paths:
                    print(f"  {kind}　{path}")
        except (OSError, ValueError, AttributeError, TypeError) as exc:
            failed = True
            print(f"  无法核对 {repo}。{exc}", file=sys.stderr)
    if not args.live:
        print("本次只做本地统计，加 --live 可从 GitHub 读取目录并比较。")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
