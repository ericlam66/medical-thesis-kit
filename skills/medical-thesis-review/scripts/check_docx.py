"""Read-only screening for selected Word review markers. Python 3.8+."""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
STORIES = re.compile(r"word/(document|header\d+|footer\d+|footnotes|endnotes)\.xml")
PLACEHOLDER = re.compile(r"【待[^】]{0,200}】|待核|待填|待补|待确认|\b(?:TODO|TBD)\b|Error! Reference source not found|错误[!！]未找到引用源", re.I)
UNIT = re.compile(r"(?<![A-Za-z])u[Ll](?![A-Za-z])")
REVISIONS = ("ins", "del", "moveFrom", "moveTo", "rPrChange", "pPrChange",
             "tblPrChange", "trPrChange", "tcPrChange", "sectPrChange")


def visible_runs(node):
    for child in node:
        if child.tag in {W + "del", W + "moveFrom", W + "p"}:
            continue
        if child.tag == W + "r":
            yield child
        else:
            yield from visible_runs(child)


def paragraph_text(paragraph):
    chunks = []
    for run in visible_runs(paragraph):
        value = "".join((n.text or "") if n.tag == W + "t" else " "
                        for n in run if n.tag in {W + "t", W + "tab", W + "br"})
        if not value:
            continue
        tag = run.find(f"{W}rPr/{W}highlight")
        color = tag.get(W + "val") if tag is not None else None
        if color == "none":
            color = None
        if chunks and chunks[-1][0] == color:
            chunks[-1][1].append(value)
        else:
            chunks.append((color, [value]))
    return [(color, "".join(parts)) for color, parts in chunks]


def inspect(path):
    counts = Counter()
    with ZipFile(path) as archive:
        if "word/document.xml" not in archive.namelist():
            raise ValueError("缺少 Word 主文档")
        for part in sorted(archive.namelist()):
            if part == "word/comments.xml":
                counts["批注记录"] += len(ET.fromstring(archive.read(part)).findall(W + "comment"))
            if not STORIES.fullmatch(part):
                continue
            root = ET.fromstring(archive.read(part))
            counts["修订标记"] += sum(1 for tag in REVISIONS for _ in root.iter(W + tag))
            for number, para in enumerate(root.iter(W + "p"), 1):
                chunks = paragraph_text(para)
                text = "".join(value for _, value in chunks)
                place = f"{Path(part).stem} 段{number}"
                for color, value in chunks:
                    if color and value.strip():
                        counts["高亮"] += 1
                        print(place, f"高亮({color})", value.strip())
                for name, pattern in [("占位或域错误", PLACEHOLDER), ("单位疑点", UNIT)]:
                    for match in pattern.finditer(text):
                        counts[name] += 1
                        print(place, name, text[max(0, match.start()-18):match.end()+18])
            for number, table in enumerate(root.iter(W + "tbl"), 1):
                repeat = table.find(f"{W}tr/{W}trPr/{W}tblHeader")
                if repeat is None or repeat.get(W + "val") in {"false", "0", "off"}:
                    counts["表首行未显式重复"] += 1
                    print(Path(part).stem, f"表{number} 若跨页，核实重复表头和续表标记")
    print("初筛计数（各类可能重叠）")
    for name in ["高亮", "占位或域错误", "单位疑点", "批注记录", "修订标记", "表首行未显式重复"]:
        print(name, counts[name])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path)
    args = parser.parse_args()
    sys.stdout.reconfigure(errors="backslashreplace")
    try:
        inspect(args.docx)
    except (OSError, BadZipFile, ET.ParseError, ValueError) as exc:
        parser.error(str(exc))
