#!/usr/bin/env python3
"""Validate Markdown against the Toca document write whitelist."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Dict, List
from urllib.parse import unquote, urlparse


FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
MARKDOWN_IMAGE_RE = re.compile(
    r"!\[(?P<alt>[^\]]*)\]\((?P<url>[^)\s]+)(?:\s+\"[^\"]*\")?\)"
)
ATTACHMENT_IMAGE_HOST_RE = re.compile(
    r"^(?:toca-stream(?:-api)?(?:\.(?:qa|t))?\.(?:17usoft\.com|17u\.cn))$",
    re.IGNORECASE,
)
PLATFORM_RANDOM_JOIN_RE = re.compile(
    r"random[0-9a-f-]{36}与attachmentId=.*$",
    re.IGNORECASE,
)
RULES = (
    (
        "markdown-link",
        re.compile(r"(?<!!)\[[^\]]+\]\([^)]*\)"),
        "Markdown links lose their href; put the raw URL on its own line",
    ),
    (
        "reference-link",
        re.compile(r"(?<!!)\[[^\]]+\]\[[^\]]*\]|^\s*\[[^\]]+\]:\s+\S+"),
        "reference-style links are not verified; put the raw URL on its own line",
    ),
    (
        "inline-code",
        re.compile(r"`+"),
        "inline-code content may be removed; use plain text or a fenced code block",
    ),
    (
        "html-or-autolink",
        re.compile(r"<(?!br\s*/?\s*>)[^>\n]+>", re.IGNORECASE),
        "HTML other than <br> and angle-bracket autolinks/placeholders are not supported; use plain text",
    ),
    (
        "strikethrough",
        re.compile(r"~~[^~\n]+~~"),
        "strikethrough is outside the verified write whitelist",
    ),
    (
        "task-list",
        re.compile(r"^\s*[-*+]\s+\[[ xX]\]\s+"),
        "task-list checkboxes are outside the verified write whitelist; use a normal list",
    ),
    (
        "footnote",
        re.compile(r"\[\^[^\]]+\]"),
        "footnotes are outside the verified write whitelist",
    ),
    (
        "italic-asterisk",
        re.compile(r"(?<!\*)\*(?!\*)[^*\n]+\*(?!\*)"),
        "italic text is outside the verified write whitelist; use plain text or bold text",
    ),
    (
        "italic-underscore",
        re.compile(r"(?<!\w)_[^_\n]+_(?!\w)"),
        "italic text is outside the verified write whitelist; use plain text or bold text",
    ),
)

ALLOWED_FORMATS = (
    "headings",
    "paragraphs",
    "hard line breaks",
    "bold text",
    "block quotes",
    "horizontal rules",
    "ordered lists",
    "unordered lists",
    "tables",
    "fenced code blocks",
    "fenced Mermaid blocks",
    "document attachment images",
    "HTML <br> line breaks",
    "raw URLs on standalone lines",
)


def attachment_image_parts(raw_url: str, expected_file_id: str = "") -> Dict[str, str]:
    decoded = unquote(html.unescape(raw_url))
    parsed = urlparse(decoded)
    if parsed.scheme.lower() not in {"http", "https"}:
        return {}
    if not ATTACHMENT_IMAGE_HOST_RE.fullmatch(parsed.hostname or ""):
        return {}

    download_path = "/stream/api/file/attachment/download"
    path_attachment_id = ""
    if parsed.path == download_path:
        url_format = "query"
    elif parsed.path.startswith(download_path + "/"):
        path_attachment_id = parsed.path[len(download_path) + 1 :].strip()
        if not path_attachment_id or "/" in path_attachment_id:
            return {}
        url_format = "path"
    else:
        return {}

    file_match = re.search(r"(?:^|&)fileId=([^&#\s]+)", parsed.query, re.IGNORECASE)
    attachment_match = re.search(r"(?:^|[&与])attachmentId=([^&#\s]+)", parsed.query, re.IGNORECASE)
    if not file_match or (not path_attachment_id and not attachment_match):
        return {}

    source_file_id = PLATFORM_RANDOM_JOIN_RE.sub("", file_match.group(1)).strip()
    attachment_id = path_attachment_id or attachment_match.group(1).strip()
    file_id = expected_file_id.strip() or source_file_id
    if not file_id or not attachment_id:
        return {}
    width_match = re.search(r"(?:^|&)width=(\d+)(?:&|$)", parsed.query, re.IGNORECASE)
    height_match = re.search(r"(?:^|&)height=(\d+)(?:&|$)", parsed.query, re.IGNORECASE)
    has_width = re.search(r"(?:^|&)width=", parsed.query, re.IGNORECASE) is not None
    has_height = re.search(r"(?:^|&)height=", parsed.query, re.IGNORECASE) is not None
    if has_width or has_height:
        if not width_match or not height_match:
            return {}
        width = int(width_match.group(1))
        height = int(height_match.group(1))
        if not (1 <= width <= 4096 and 1 <= height <= 4096):
            return {}
    result = {
        "scheme": parsed.scheme.lower(),
        "host": (parsed.hostname or "").lower(),
        "fileId": file_id,
        "sourceFileId": source_file_id,
        "attachmentId": attachment_id,
        "urlFormat": url_format,
    }
    if has_width:
        result["width"] = str(width)
        result["height"] = str(height)
    return result


def canonical_attachment_image_url(raw_url: str, expected_file_id: str = "") -> str:
    parts = attachment_image_parts(raw_url, expected_file_id)
    if not parts:
        return ""
    host = parts["host"]
    if ".t." in host:
        canonical_host = "toca-stream-api.t.17u.cn"
    else:
        canonical_host = "toca-stream-api.17u.cn"
    canonical = (
        f"https://{canonical_host}/stream/api/file/attachment/download/"
        f"{parts['attachmentId']}?fileId={parts['fileId']}"
    )
    if parts.get("width") and parts.get("height"):
        canonical += f"&width={parts['width']}&height={parts['height']}"
    return canonical


def normalize_attachment_image_urls(text: str, expected_file_id: str = "") -> str:
    def replace(match: re.Match[str]) -> str:
        canonical = canonical_attachment_image_url(match.group("url"), expected_file_id)
        if not canonical:
            return match.group(0)
        return f"![{match.group('alt')}]({canonical})"

    return MARKDOWN_IMAGE_RE.sub(replace, text)


def validate_markdown_write(text: str) -> List[Dict[str, object]]:
    violations: List[Dict[str, object]] = []
    in_fence = False
    fence_marker = ""

    for line_number, line in enumerate(text.replace("\r\n", "\n").replace("\r", "\n").split("\n"), start=1):
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(1)
            if not in_fence:
                in_fence = True
                fence_marker = marker[0]
            elif marker[0] == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if in_fence:
            continue

        for match in MARKDOWN_IMAGE_RE.finditer(line):
            if attachment_image_parts(match.group("url")):
                continue
            violations.append({
                "rule": "markdown-image-url",
                "line": line_number,
                "column": match.start() + 1,
                "excerpt": match.group(0)[:160],
                "message": (
                    "Markdown images must use a Toca document attachment download URL "
                    "containing both fileId and attachmentId"
                ),
            })

        for rule, pattern, message in RULES:
            for match in pattern.finditer(line):
                violations.append({
                    "rule": rule,
                    "line": line_number,
                    "column": match.start() + 1,
                    "excerpt": match.group(0)[:160],
                    "message": message,
                })

    if in_fence:
        violations.append({
            "rule": "unclosed-fence",
            "line": len(text.splitlines()) or 1,
            "column": 1,
            "excerpt": "",
            "message": "fenced code block is not closed",
        })
    return violations


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Validate Markdown before writing to a Toca document")
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    path = Path(args.input).expanduser()
    text = path.read_text(encoding="utf-8-sig")
    violations = validate_markdown_write(text)
    payload = {
        "success": not violations,
        "supported": not violations,
        "input": str(path),
        "allowedFormats": list(ALLOWED_FORMATS),
        "violations": violations,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if not violations else 2


if __name__ == "__main__":
    sys.exit(main())
