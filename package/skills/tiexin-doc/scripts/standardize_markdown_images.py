#!/usr/bin/env python3
"""Extract wiki image attachments and replace them with standard Markdown text."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Match, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from markdown_write_policy import attachment_image_parts


IMAGE_RE = re.compile(r"!?\[(?P<alt>[^\]]*)\]\((?P<url>[^)\s]+)(?:\s+\"[^\"]*\")?\)")


def read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8-sig")


def write_text(path: str, text: str) -> None:
    with Path(path).open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def attachment_item(index: int, match: Match[str], text: str) -> Dict[str, object]:
    raw_url = html.unescape(match.group("url"))
    parts = attachment_image_parts(raw_url)
    return {
        "index": index,
        "line": text.count("\n", 0, match.start()) + 1,
        "alt": match.group("alt"),
        "markdown": match.group(0),
        "url": raw_url,
        "fileId": parts.get("fileId", ""),
        "attachmentId": parts.get("attachmentId", ""),
    }


def extract_images(text: str) -> List[Dict[str, object]]:
    items: List[Dict[str, object]] = []
    for match in IMAGE_RE.finditer(text):
        item = attachment_item(len(items) + 1, match, text)
        if item["attachmentId"]:
            items.append(item)
    return items


def cmd_extract(args: argparse.Namespace) -> int:
    text = read_text(args.input)
    payload = {"source": args.input, "images": extract_images(text)}
    output = json.dumps(payload, ensure_ascii=False, indent=2)
    if args.output:
        write_text(args.output, output + "\n")
    else:
        print(output)
    return 0


def load_replacements(path: str) -> List[Dict[str, object]]:
    data = json.loads(read_text(path))
    if isinstance(data, list):
        replacements = data
    elif isinstance(data, dict):
        replacements = data.get("replacements", [])
    else:
        raise SystemExit("replacement file must be a list or an object with replacements")
    if not isinstance(replacements, list):
        raise SystemExit("replacements must be a list")
    return replacements


def replacement_maps(replacements: List[Dict[str, object]]) -> Tuple[Dict[int, str], Dict[str, str]]:
    by_index: Dict[int, str] = {}
    by_attachment: Dict[str, str] = {}
    for entry in replacements:
        if not isinstance(entry, dict):
            raise SystemExit("each replacement must be an object")
        markdown = str(entry.get("replacementMarkdown", "")).strip()
        if not markdown:
            raise SystemExit("replacementMarkdown is required")
        if "index" in entry:
            by_index[int(entry["index"])] = markdown
        if "attachmentId" in entry:
            by_attachment[str(entry["attachmentId"])] = markdown
    return by_index, by_attachment


def cmd_replace(args: argparse.Namespace) -> int:
    text = read_text(args.input)
    images = extract_images(text)
    replacements = load_replacements(args.replacements) if args.replacements else []
    by_index, by_attachment = replacement_maps(replacements)
    missing: List[str] = []
    replaced_count = 0
    kept_count = 0
    placeholder_count = 0

    parts: List[str] = []
    pos = 0
    image_index = 0
    for match in IMAGE_RE.finditer(text):
        item = attachment_item(image_index + 1, match, text)
        attachment_id = str(item["attachmentId"])
        if not attachment_id:
            continue
        image_index += 1
        index = int(item["index"])
        replacement = by_attachment.get(attachment_id) or by_index.get(index)
        parts.append(text[pos : match.start()])
        if replacement:
            parts.append(replacement)
            replaced_count += 1
        elif args.unresolved == "keep":
            parts.append(match.group(0))
            kept_count += 1
        elif args.unresolved == "placeholder":
            parts.append(f"> 图片内容未解析：attachmentId={attachment_id}")
            placeholder_count += 1
        else:
            missing.append(f"index={index}, attachmentId={attachment_id}")
            parts.append(match.group(0))
        pos = match.end()

    parts.append(text[pos:])
    result = "".join(parts)
    if missing:
        raise SystemExit("missing replacements for: " + "; ".join(missing))
    if args.require_no_images and extract_images(result):
        raise SystemExit("standard Markdown still contains wiki image attachment links")
    write_text(args.output, result)
    removed_references = replaced_count + placeholder_count
    print(json.dumps({
        "output": args.output,
        "imageCount": len(images),
        "replacedImages": replaced_count,
        "keptImages": kept_count,
        "placeholderImages": placeholder_count,
        "analysisOnly": removed_references > 0,
        "writebackSafe": removed_references == 0,
        "message": "analysis Markdown must not be pushed directly; preserve source attachment links in the sync file" if removed_references > 0 else "attachment links were preserved",
    }, ensure_ascii=False))
    return 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Create standard Markdown by replacing wiki image attachments")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("extract", help="extract image attachment manifest")
    p.add_argument("--input", required=True)
    p.add_argument("--output", default="")
    p.set_defaults(func=cmd_extract)

    p = sub.add_parser("replace", help="replace image attachment Markdown with parsed content")
    p.add_argument("--input", required=True)
    p.add_argument("--replacements", default="")
    p.add_argument("--output", required=True)
    p.add_argument("--unresolved", choices=["error", "keep", "placeholder"], default="error")
    p.add_argument("--require-no-images", action="store_true")
    p.set_defaults(func=cmd_replace)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
