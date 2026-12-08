#!/usr/bin/env python3
"""Check English/`_ZH.md` rule sync and Markdown path/link integrity.

Checks root `AGENTS.md`/`AGENTS_ZH.md` and all Markdown rule pairs under `common/`.
Skips `README*.md` for translation pairing (still checks their links/paths) and ignores `personal/`.
Compares structure only: heading levels, list items, table rows, code fences,
and the inline code spans and numbers used outside code blocks (every English
span and number must also appear in the Chinese file; the Chinese file may add
more, such as "2 倍" for "twice").
Also verifies relative Markdown links and `~/agent-global-context/...` paths
owned by this repository (excluding optional `personal/` paths).
Exits with status 1 when any problem is found.
"""

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROOT_FILES = ("README.md", "AGENTS.md", "AGENTS_ZH.md")
CONTEXT_DIRS = ("common",)

HEADING = re.compile(r"^(#{1,6})\s")
LIST_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+\.)\s")
TABLE_ROW = re.compile(r"^\s*\|")
FENCE = re.compile(r"^\s*```")
INLINE_CODE = re.compile(r"`([^`\n]+)`")
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")
CONTEXT_PATH = re.compile(r"~/agent-global-context/([A-Za-z0-9_./-]+)")
# Thresholds such as "10 minutes" or "3 times"; digits inside words like IPv6 are not numbers.
# ASCII mode keeps Chinese characters out of \w, so "超过10分钟" still yields 10.
NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?(?!\w)", re.ASCII)


def outline(path):
    headings, items, table_rows, fences = [], [], 0, 0
    inline = Counter()
    numbers = Counter()
    in_code = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line):
            fences += 1
            in_code = not in_code
            continue
        if in_code:
            continue
        if match := HEADING.match(line):
            headings.append(len(match.group(1)))
        if match := LIST_ITEM.match(line):
            items.append(len(match.group(1)))
        if TABLE_ROW.match(line):
            table_rows += 1
        inline.update(INLINE_CODE.findall(line))
        numbers.update(NUMBER.findall(INLINE_CODE.sub("", line)))
    return {
        "heading levels": headings,
        "list item indents": items,
        "table rows": table_rows,
        "code fences": fences,
        "inline code": inline,
        "numbers": numbers,
    }


def describe(key, english, chinese):
    if isinstance(english, list):
        return f"{key}: {len(english)} vs {len(chinese)} ({english} vs {chinese})"
    return f"{key}: {english} vs {chinese}"


def iter_markdown_files(root):
    for filename in ROOT_FILES:
        candidate = root / filename
        if candidate.exists():
            yield candidate
    for directory in CONTEXT_DIRS:
        base = root / directory
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.md")):
            yield path


def check_links(path, root):
    problems = []
    relative = path.relative_to(root)
    in_code = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code:
            continue
        for href in MD_LINK.findall(line):
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_part = href.split("#", 1)[0]
            if not target_part:
                continue
            if not (path.parent / target_part).resolve().exists():
                problems.append(f"{relative}: broken link: {href}")
        for raw_rel in CONTEXT_PATH.findall(line):
            rel = raw_rel.rstrip(".,;:")
            if not rel or rel.endswith("/") or any(ch in rel for ch in "{<*"):
                continue
            if rel.startswith("personal/"):
                continue
            if not (root / rel).exists():
                problems.append(f"{relative}: missing path: ~/agent-global-context/{rel}")
    return problems


def find_problems(root=ROOT):
    problems = []
    for path in iter_markdown_files(root):
        problems.extend(check_links(path, root))
        if path.name.startswith("README"):
            continue
        relative = path.relative_to(root)
        if path.stem.endswith("_ZH"):
            english = path.with_name(path.stem[: -len("_ZH")] + ".md")
            if not english.exists():
                problems.append(f"{relative}: no English counterpart")
            continue
        chinese = path.with_name(path.stem + "_ZH.md")
        if not chinese.exists():
            problems.append(f"{relative}: no Chinese counterpart")
            continue
        english_outline, chinese_outline = outline(path), outline(chinese)
        for key, value in english_outline.items():
            if isinstance(value, Counter):
                if value - chinese_outline[key]:
                    missing = sorted((value - chinese_outline[key]).elements())
                    problems.append(f"{relative}: {key} missing in Chinese: {missing}")
            elif value != chinese_outline[key]:
                problems.append(f"{relative}: {describe(key, value, chinese_outline[key])}")
    return problems


def main():
    problems = find_problems(ROOT)
    for problem in problems:
        print(problem)
    if problems:
        print(f"{len(problems)} problem(s) found.")
        return 1
    print("All English and Chinese rule files and links are in sync.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
