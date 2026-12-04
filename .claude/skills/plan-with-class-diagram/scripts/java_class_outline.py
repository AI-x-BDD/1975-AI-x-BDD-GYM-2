# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""從入口類別出發，解析 Java 原始碼中相關類別的結構與依賴，輸出 Markdown。"""

import argparse
import re
import sys
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path

COMMENT_OR_STRING = re.compile(
    r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S
)
TYPE_DECL = re.compile(
    r"\b(class|interface|enum|record)\s+([A-Z]\w*)"
    r"(?:\s*<[^{]*?>)?(?:\s*\([^)]*\))?"
    r"(?:\s+extends\s+([\w.<>,\s]+?))?"
    r"(?:\s+implements\s+([\w.<>,\s]+?))?\s*\{"
)
CAPITALIZED = re.compile(r"\b[A-Z]\w*\b")


@dataclass
class JavaType:
    name: str
    kind: str
    path: Path
    extends: list[str] = field(default_factory=list)
    implements: list[str] = field(default_factory=list)
    uses: set[str] = field(default_factory=set)


def type_names(text: str | None) -> list[str]:
    if not text:
        return []
    return [n for n in CAPITALIZED.findall(re.sub(r"<[^>]*>", "", text))]


def scan(src: Path) -> dict[str, JavaType]:
    types: dict[str, JavaType] = {}
    bodies: dict[str, str] = {}
    for path in sorted(src.rglob("*.java")):
        code = COMMENT_OR_STRING.sub(" ", path.read_text(encoding="utf-8", errors="ignore"))
        for m in TYPE_DECL.finditer(code):
            kind, name, ext, impl = m.groups()
            if name in types:
                continue
            types[name] = JavaType(name, kind, path.relative_to(src), type_names(ext), type_names(impl))
            bodies[name] = code
    for name, code in bodies.items():
        t = types[name]
        tokens = set(CAPITALIZED.findall(code))
        t.uses = {n for n in tokens if n in types and n != name} - set(t.extends) - set(t.implements)
    return types


def collect(types: dict[str, JavaType], entry: str, limit: int) -> tuple[list[JavaType], int]:
    seen, order, queue = {entry}, [], deque([entry])
    while queue:
        t = types[queue.popleft()]
        order.append(t)
        for dep in sorted(set(t.extends + t.implements) | t.uses):
            if dep in types and dep not in seen:
                seen.add(dep)
                queue.append(dep)
    return order[:limit], max(0, len(order) - limit)


def render(selected: list[JavaType], hidden: int) -> str:
    names = {t.name for t in selected}
    lines = ["## 類別清單", "", "| 類別 | 種類 | 檔案 |", "|---|---|---|"]
    lines += [f"| {t.name} | {t.kind} | `{t.path}` |" for t in selected]
    lines += ["", "## 類別關係", "", "```mermaid", "classDiagram"]
    for t in selected:
        lines += [f"    {p} <|-- {t.name}" for p in t.extends if p in names]
        lines += [f"    {i} <|.. {t.name}" for i in t.implements if i in names]
        lines += [f"    {t.name} --> {u}" for u in sorted(t.uses) if u in names]
    lines.append("```")
    if hidden:
        lines += ["", f"（另有 {hidden} 個相關類別未列出，可調高 --max-classes）"]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--src", required=True, help="Java 原始碼根目錄")
    parser.add_argument("--entry", required=True, help="開始解析的入口類別名稱，例如 OrderService")
    parser.add_argument("--max-classes", type=int, default=30, help="最多列出幾個類別（預設 30）")
    args = parser.parse_args()

    src = Path(args.src)
    if not src.is_dir():
        print(f"找不到目錄：{src}", file=sys.stderr)
        sys.exit(1)
    types = scan(src)
    if args.entry not in types:
        print(f"在 {src} 找不到類別：{args.entry}", file=sys.stderr)
        sys.exit(1)
    print(render(*collect(types, args.entry, args.max_classes)))


if __name__ == "__main__":
    main()
