#!/usr/bin/env python3
"""Pre-publish check for xnews Markdown reports.

Usage:
  check_reports.py FILE [FILE ...]
  check_reports.py --date YYYY-MM-DD [--draft-root /workspace/News]

Exit 0 only if every checked file passes. Frontmatter is ignored.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Internal editorial / pipeline notes that must not appear in reader-facing body.
BANNED = [
    "可起草",
    "见 Daily",
    "见第 ",
    "诚实空窗",
    "诚实薄报",
    "跳过硬新闻位",
    "硬新闻位",
    "例行 08:00",
    "例行未跑",
    "routine missed",
    "检索说明",
    "薄日报",
    "薄日观察",
    "不在本版抢跑",
    "逐 commit",
    "不进必读",
    "再升格",
    "适合进 Daily",
    "中英 Daily 头条",
    "判断：中英头条",
    "本运行抓取",
    "writable items",
]

LINK = re.compile(r"https?://")
# A body item that is only a bold title, optionally followed by a label.
TITLE_ONLY = re.compile(
    r"^\s*(?:\d+\.|-)\s+\*\*[^*]+\*\*\s*(?:[（(][^）)]*[）)])?\s*[。.]?\s*(?:[（(][^）)]*[）)])?\s*$"
)


def split_body(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2]
    return text


def check_file(path: Path) -> list[str]:
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")
    body = split_body(text)
    if not body.strip():
        return [f"{path}: empty body"]

    for phrase in BANNED:
        if phrase in body:
            problems.append(f"{path}: internal note in body: {phrase!r}")

    links = len(LINK.findall(body))
    if links == 0:
        problems.append(f"{path}: body has no source link")

    items = []
    title_only = 0
    for line in body.splitlines():
        if re.match(r"^\s*(?:\d+\.|-)\s+\*\*", line):
            items.append(line)
            if TITLE_ONLY.match(line) or (
                len(re.sub(r"\s+", "", line)) < 80 and LINK.search(line) is None and "。" not in line.split("**")[-1]
            ):
                # short bullet whose text after the bold title is only a label
                tail = line.split("**")[-1]
                tail_plain = re.sub(r"[（(][^）)]*[）)]", "", tail)
                tail_plain = re.sub(r"[\s。.:：;；,，/|·\-—]+", "", tail_plain)
                if len(tail_plain) < 18 and LINK.search(line) is None:
                    title_only += 1
    if items and title_only >= max(1, (len(items) + 1) // 2) and links == 0:
        problems.append(f"{path}: most items are titles only ({title_only}/{len(items)})")
    elif items and title_only == len(items) and len(items) >= 2:
        problems.append(f"{path}: every item is a title with no explanation ({title_only}/{len(items)})")

    # Very short reader body is a signal of an outline, not proof by itself.
    body_bytes = len(body.encode("utf-8"))
    if body_bytes < 1200:
        problems.append(f"{path}: body is only {body_bytes} bytes, too short to carry the stories")

    return problems


def files_for_date(root: Path, date: str) -> list[Path]:
    names = [
        root / "Daily" / f"{date}-x-ai-daily.md",
        root / "Daily" / f"{date}-x-ai-daily.en.md",
        root / "Chinese-Topics" / f"{date}-cn-topic-brief.md",
        root / "Chinese-Topics" / f"{date}-cn-topic-brief.en.md",
        root / "English-Topics" / f"{date}-en-topic-brief.md",
        root / "English-Topics" / f"{date}-en-topic-brief.en.md",
    ]
    missing = [p for p in names if not p.exists()]
    if missing:
        for p in missing:
            print(f"MISSING {p}", file=sys.stderr)
    return [p for p in names if p.exists()], missing


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--date")
    ap.add_argument("--draft-root", default="/workspace/News")
    args = ap.parse_args()

    paths: list[Path] = [Path(f) for f in args.files]
    missing: list[Path] = []
    if args.date:
        found, missing = files_for_date(Path(args.draft_root), args.date)
        paths.extend(found)
    if not paths and not missing:
        ap.error("pass files or --date")

    problems: list[str] = [f"MISSING {p}" for p in missing]
    for p in paths:
        if not p.exists():
            problems.append(f"MISSING {p}")
            continue
        problems.extend(check_file(p))

    if problems:
        print("FAIL")
        for line in problems:
            print(line)
        return 1
    print(f"OK {len(paths)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
