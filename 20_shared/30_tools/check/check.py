"""check.py - read-only self-check of this skeleton: relative links resolve, headers are complete, cards have no header placeholders, rulebook part count.
Usage: python 20_shared/30_tools/check/check.py [--root DIR] [--parts N]
Exit codes: 0 no problems; 1 problems found; 2 failed midway (e.g. root not found).
"""
import argparse
import re
import sys
from pathlib import Path

TOOL = "check"
PARTS = 28  # 5 volumes, 28 parts (10_rulebook/README.md)
REQUIRED_KEYS = ("type", "title", "status")
SECTIONS = ("Brief", "Core", "Reference")
HEADER_DIRS = ("10_rulebook", "20_shared")
CARDS_DIR = "20_shared/20_work/cards"
TEMPLATE_PREFIX = "_template"  # templates keep their placeholders on purpose
PLACEHOLDER = re.compile(r"<[^<>\n]+>")
LINK_SUFFIXES = (".md", ".html")
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
HTML_LINK = re.compile(r"""(?:href|src)="([^"]+)\"""")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)  # links shown as code are examples, not links
FRONT = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
VOLUME_DIR = re.compile(r"^\d\d_")


def find_root(start):
    for p in [start, *start.parents]:
        if (p / "START-HERE.md").is_file() and (p / "10_rulebook").is_dir():
            return p
    return None


def files(root, suffixes):
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix in suffixes and ".git" not in p.relative_to(root).parts:
            yield p


def check_links(root):
    bad = []
    for p in files(root, LINK_SUFFIXES):
        text = p.read_text(encoding="utf-8")
        if p.suffix == ".md":
            text = CODE.sub("", text)
        pattern = MD_LINK if p.suffix == ".md" else HTML_LINK
        for target in pattern.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue
            if "<" in target or "〔" in target:  # placeholder, e.g. <project>
                continue
            path = target.split("#", 1)[0].split("?", 1)[0]
            if path and not (p.parent / path).exists():
                bad.append(f"{p.relative_to(root).as_posix()} 連到不存在的 {target}")
    return bad


def check_headers(root):
    bad = []
    for d in HEADER_DIRS:
        base = root / d
        if not base.is_dir():
            continue
        for p in files(base, (".md",)):
            rel = p.relative_to(root).as_posix()
            text = p.read_text(encoding="utf-8")
            m = FRONT.match(text)
            if not m:
                bad.append(f"{rel} 沒有 front matter")
                continue
            keys = set(re.findall(r"^([A-Za-z_]+):", m.group(1), re.M))
            missing = [k for k in REQUIRED_KEYS if k not in keys]
            if missing:
                bad.append(f"{rel} front matter 缺 {'、'.join(missing)}")
            if is_part(root, p):
                found = re.findall(r"^## (Brief|Core|Reference)\s*$", text, re.M)
                if tuple(found) != SECTIONS:
                    bad.append(f"{rel} 段落應為 Brief、Core、Reference 依序各 1，實際 {found}")
    return bad


def check_cards(root):
    bad = []
    base = root / CARDS_DIR
    if not base.is_dir():
        return bad
    for p in files(base, (".md",)):
        if p.name.startswith(TEMPLATE_PREFIX):
            continue
        m = FRONT.match(p.read_text(encoding="utf-8"))
        found = PLACEHOLDER.findall(m.group(1)) if m else []
        if found:
            bad.append(f"{p.relative_to(root).as_posix()} 檔頭還有佔位 {'、'.join(dict.fromkeys(found))}")
    return bad


def is_part(root, p):
    base = root / "10_rulebook"
    if base not in p.parents:
        return False
    rel = p.relative_to(base).parts
    return len(rel) == 2 and VOLUME_DIR.match(rel[0]) is not None and rel[0] < "50"


def parts(root):
    base = root / "10_rulebook"
    return [p for p in files(base, (".md",)) if is_part(root, p)]


def main():
    ap = argparse.ArgumentParser(description="骨架自檢（唯讀）")
    ap.add_argument("--root", help="骨架根目錄（預設從本檔往上找有 START-HERE.md 的夾）")
    ap.add_argument("--parts", type=int, default=PARTS, help=f"規章份數應為幾份（預設 {PARTS}）")
    a = ap.parse_args()
    if a.root:
        root = Path(a.root)
        if not root.is_absolute():
            root = (Path.cwd() / root).resolve()
            print(f"[{TOOL}] OK --root 轉成絕對路徑 {root}")
        root = root if find_root(root) == root else None
    else:
        root = find_root(Path(__file__).resolve().parent)
    if root is None:
        print(f"[{TOOL}] STOP 找不到骨架根目錄（要有 START-HERE.md 與 10_rulebook/）")
        return 2
    try:
        problems = check_links(root) + check_headers(root) + check_cards(root)
        n = len(parts(root))
    except (OSError, UnicodeDecodeError) as e:
        print(f"[{TOOL}] FAIL 讀檔失敗：{e}")
        return 2
    if n != a.parts:
        problems.append(f"規章份數 {n}，應為 {a.parts}（10_rulebook/<NN_卷>/*.md，卷號 00–40）")
    for msg in problems:
        print(f"[{TOOL}] FAIL {msg}")
    if problems:
        print(f"[{TOOL}] FAIL 共 {len(problems)} 項")
        return 1
    print(f"[{TOOL}] OK 連結、檔頭、卡檔頭、規章 {n} 份皆通過")
    return 0


if __name__ == "__main__":
    sys.exit(main())
