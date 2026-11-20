#!/usr/bin/env python3
"""Synchronize a wiki document with a local Markdown file."""

from __future__ import annotations

import argparse
import difflib
import hashlib
import html
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import parse_qs, urlparse


SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from markdown_write_policy import (
    attachment_image_parts,
    normalize_attachment_image_urls,
    validate_markdown_write,
)


STATE_VERSION = 1
MARKDOWN_LINK_RE = re.compile(r"!?\[([^\]]*)\]\(([^)]*)\)")
READBACK_DELAYS = (0.0, 0.5, 1.5)
FENCE_OPEN_RE = re.compile(r"^(?P<indent>\s*)(?P<fence>`{3,}|~{3,})(?P<info>.*)$")
CODE_ELEMENT_RE = re.compile(
    r"<(?P<tag>codeblock|mermaid)\b(?P<attrs>[^>]*)>"
    r"(?P<body>.*?)</(?P=tag)\s*>",
    re.IGNORECASE | re.DOTALL,
)
CODE_ELEMENT_OPEN_RE = re.compile(r"<(?:codeblock|mermaid)\b", re.IGNORECASE)
CODE_ELEMENT_CLOSE_RE = re.compile(r"</(?:codeblock|mermaid)\s*>", re.IGNORECASE)
LANGUAGE_ATTR_RE = re.compile(
    r"\blanguage\s*=\s*(?P<quote>[\"'])(?P<value>.*?)(?P=quote)",
    re.IGNORECASE | re.DOTALL,
)


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def normalize_text(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def normalize_platform_table_cell_breaks(text: str) -> str:
    lines: List[str] = []
    in_fence = False
    for line in normalize_text(text).split("\n"):
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            lines.append(line)
            in_fence = not in_fence
            continue
        if not in_fence and stripped.startswith("|") and stripped.count("|") >= 2:
            line = re.sub(
                r"(?<!\\)(\|[ \t]*)(?:<br\s*/?>[ \t]*)+",
                r"\1",
                line,
                flags=re.IGNORECASE,
            )
        lines.append(line)
    return "\n".join(lines)


def markdown_attachment_ids(text: str) -> List[str]:
    attachment_ids: List[str] = []
    for match in MARKDOWN_LINK_RE.finditer(text):
        raw_url = html.unescape(match.group(2).strip().split(maxsplit=1)[0])
        parts = attachment_image_parts(raw_url)
        if parts:
            attachment_ids.append(parts["attachmentId"])
    return attachment_ids


def attachment_protection_report(source: str, candidate: str) -> Dict[str, Any]:
    source_ids = markdown_attachment_ids(source)
    candidate_ids = markdown_attachment_ids(candidate)
    source_counts = Counter(source_ids)
    candidate_counts = Counter(candidate_ids)
    missing = [
        {"attachmentId": attachment_id, "count": count - candidate_counts[attachment_id]}
        for attachment_id, count in source_counts.items()
        if candidate_counts[attachment_id] < count
    ]

    source_index = 0
    for attachment_id in candidate_ids:
        if source_index < len(source_ids) and attachment_id == source_ids[source_index]:
            source_index += 1
    preserved_order = source_index == len(source_ids)
    return {
        "safe": not missing and preserved_order,
        "sourceAttachmentCount": len(source_ids),
        "candidateAttachmentCount": len(candidate_ids),
        "missingAttachments": missing,
        "preservedOrder": preserved_order,
    }


def sha256_text(text: str) -> str:
    return hashlib.sha256(normalize_text(text).encode("utf-8")).hexdigest()


def canonical_text(text: str) -> str:
    lines: List[str] = []
    paragraph: List[str] = []
    in_fence = False

    def flush_paragraph() -> None:
        if paragraph:
            lines.append(" ".join(paragraph))
            paragraph.clear()

    for line in normalize_text(text).split("\n"):
        stripped = line.rstrip()
        if not stripped:
            flush_paragraph()
            continue
        if stripped.lstrip().startswith("```"):
            flush_paragraph()
            lines.append(stripped)
            in_fence = not in_fence
            continue
        canonical_line = stripped if in_fence else canonicalize_markdown_links(stripped)
        if in_fence or is_structural_markdown_line(canonical_line):
            flush_paragraph()
            lines.append(canonical_line)
            continue
        paragraph.append(canonical_line)
    flush_paragraph()
    return "\n".join(lines)


def canonicalize_markdown_links(line: str) -> str:
    if "![" not in line and "](" not in line:
        return line
    parts: List[str] = []
    start = 0
    in_code = False
    i = 0
    while i < len(line):
        if line[i] != "`":
            i += 1
            continue
        segment = line[start:i]
        if in_code:
            parts.append(segment)
        else:
            parts.append(MARKDOWN_LINK_RE.sub(lambda match: match.group(1), segment))
        tick_start = i
        while i < len(line) and line[i] == "`":
            i += 1
        parts.append(line[tick_start:i])
        start = i
        in_code = not in_code
    tail = line[start:]
    if in_code:
        parts.append(tail)
    else:
        parts.append(MARKDOWN_LINK_RE.sub(lambda match: match.group(1), tail))
    return "".join(parts)


def unescape_markdown_punctuation(text: str) -> str:
    return re.sub(r"\\([\\`*{}\[\]()#+.!_>\-])", r"\1", text)


def is_structural_markdown_line(line: str) -> bool:
    stripped = line.lstrip()
    if stripped.startswith(("#", "-", "*", "+", ">", "|")):
        return True
    if len(stripped) >= 3 and set(stripped) <= {"-"}:
        return True
    if len(stripped) >= 3 and set(stripped) <= {"*"}:
        return True
    if len(stripped) >= 3 and set(stripped) <= {"_"}:
        return True
    if re_numbered_list(stripped):
        return True
    return False


def re_numbered_list(line: str) -> bool:
    prefix = line.split(maxsplit=1)[0] if line.split(maxsplit=1) else line
    if not prefix.endswith("."):
        return False
    return prefix[:-1].isdigit()


def comparison_sha(text: str) -> str:
    return sha256_text(canonical_text(text))


def collapse_inline_whitespace(text: str) -> str:
    parts: List[str] = []
    start = 0
    in_code = False
    i = 0
    while i < len(text):
        if text[i] != "`":
            i += 1
            continue
        segment = text[start:i]
        parts.append(segment if in_code else " ".join(segment.split()))
        tick_start = i
        while i < len(text) and text[i] == "`":
            i += 1
        parts.append(text[tick_start:i])
        start = i
        in_code = not in_code
    tail = text[start:]
    parts.append(tail if in_code else " ".join(tail.split()))
    return "".join(parts)


def normalize_table_line(line: str) -> str:
    stripped = line.strip().strip("|")
    cells = [collapse_inline_whitespace(re.sub(r"^(?:<br\s*/?>)+", "", cell.strip(), flags=re.IGNORECASE)) for cell in stripped.split("|")]
    if cells and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells):
        cells = ["---" for _ in cells]
    return "|" + "|".join(cells) + "|"


def normalize_structural_line(line: str) -> str:
    stripped = line.strip().replace("\u00a0", " ")
    if stripped.startswith("|") and "|" in stripped[1:]:
        return normalize_table_line(stripped)
    if re.fullmatch(r"[-*_]{3,}", stripped):
        return "---"
    heading = re.match(r"^(#{1,6})\s*(.*)$", stripped)
    if heading:
        return f"{heading.group(1)} {collapse_inline_whitespace(heading.group(2))}".rstrip()
    unordered = re.match(r"^[-*+]\s+(.*)$", stripped)
    if unordered:
        return f"- {collapse_inline_whitespace(unordered.group(1))}"
    ordered = re.match(r"^\d+\.\s+(.*)$", stripped)
    if ordered:
        return f"1. {collapse_inline_whitespace(ordered.group(1))}"
    quote = re.match(r"^>\s*(.*)$", stripped)
    if quote:
        return f"> {collapse_inline_whitespace(quote.group(1))}".rstrip()
    return collapse_inline_whitespace(stripped)


def platform_semantic_text(text: str) -> str:
    result: List[str] = []
    in_fence = False
    for line in canonical_text(text).split("\n"):
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            result.append(line)
            in_fence = not in_fence
            continue
        result.append(line if in_fence else normalize_structural_line(line))
    return "\n".join(result)


def content_equivalent_text(text: str) -> str:
    result: List[str] = []
    visible: List[str] = []
    in_fence = False

    def flush_visible() -> None:
        if visible:
            result.append("TEXT " + " ".join(visible))
            visible.clear()

    for raw_line in normalize_text(text).split("\n"):
        stripped = raw_line.lstrip()
        if stripped.startswith(("```", "~~~")):
            flush_visible()
            result.append("FENCE " + stripped.rstrip())
            in_fence = not in_fence
            continue
        if in_fence:
            result.append("CODE " + raw_line)
            continue

        line = unescape_markdown_punctuation(canonicalize_markdown_links(raw_line)).replace("\u00a0", " ")
        line = re.sub(r"<br\s*/?>", " ", line, flags=re.IGNORECASE).strip()
        if not line:
            continue
        if line.startswith("|") and "|" in line[1:]:
            table_line = normalize_table_line(line)
            cells = table_line.strip("|").split("|")
            if cells and all(cell == "---" for cell in cells):
                continue
            line = " ".join(cells)
        elif re.fullmatch(r"[-*_]{3,}", line):
            continue
        else:
            line = re.sub(r"^#{1,6}\s*", "", line)
            line = re.sub(r"^[-*+]\s+", "", line)
            line = re.sub(r"^\d+\.\s+", "", line)
            line = re.sub(r"^>\s*", "", line)
        line = collapse_inline_whitespace(line)
        if line:
            visible.append(line)
    flush_visible()
    return "\n".join(result)


def verification_explanation(mode: str) -> str:
    explanations = {
        "exact": "readback matches the authored Markdown after line-ending normalization",
        "wiki-canonical": "readback differs only in blank lines, soft wrapping, or displayed link text",
        "platform-semantic": "readback differs only in known table, list, spacing, or link normalization",
        "content-equivalent": "visible text order and fenced code are preserved; platform changed paragraph or block formatting",
        "attachment-loss": "readback no longer contains every attachment reference in its original order; review the document before further writes",
        "readback-unavailable": "overwrite succeeded but no readback was available for verification",
        "mismatch": "overwrite succeeded but normalized readback still differs; review the saved diff before further writes",
    }
    return explanations.get(mode, explanations["mismatch"])


def compare_markdown(expected: str, actual: str) -> Tuple[bool, str]:
    if sha256_text(expected) == sha256_text(actual):
        return True, "exact"
    if comparison_sha(expected) == comparison_sha(actual):
        return True, "wiki-canonical"
    if sha256_text(platform_semantic_text(expected)) == sha256_text(platform_semantic_text(actual)):
        return True, "platform-semantic"
    if sha256_text(content_equivalent_text(expected)) == sha256_text(content_equivalent_text(actual)):
        return True, "content-equivalent"
    return False, "mismatch"


def markdown_metrics(text: str) -> Dict[str, int]:
    normalized = normalize_text(text)
    lines = normalized.split("\n")
    return {
        "lineCount": len(lines),
        "blankLineCount": sum(1 for line in lines if not line.strip()),
        "markdownLinkCount": len(MARKDOWN_LINK_RE.findall(normalized)),
        "tableBreakCount": len(re.findall(r"<br\s*/?>", normalized, flags=re.IGNORECASE)),
        "fenceLineCount": sum(1 for line in lines if line.lstrip().startswith(("```", "~~~"))),
    }


def normalization_summary(expected: str, actual: str) -> Dict[str, Any]:
    local = markdown_metrics(expected)
    remote = markdown_metrics(actual)
    return {
        "local": local,
        "remote": remote,
        "deltaRemoteMinusLocal": {key: remote[key] - local[key] for key in local},
    }


def read_text(path: Path) -> str:
    return normalize_text(path.read_text(encoding="utf-8-sig"))


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(normalize_text(text))


def default_exe() -> Path:
    if platform.system().lower() == "windows":
        base = Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData" / "Local")))
        return base / "tiexin-cli" / "bin" / "tiexin-cli.exe"
    return Path.home() / ".tiexin-cli" / "bin" / "tiexin-cli"


def find_cli(explicit: str = "") -> str:
    if explicit:
        return explicit
    found = shutil.which("tiexin-cli")
    if found:
        return found
    exe = default_exe()
    if exe.exists():
        return str(exe)
    raise SystemExit("tiexin-cli not found; run scripts/tiexin_cli_helper.py install first")


def extract_fid(raw: str) -> str:
    raw = raw.strip()
    if not raw:
        return ""
    parsed = urlparse(raw)
    fid = parse_qs(parsed.query).get("fid", [""])[0]
    if fid:
        return fid
    if "fid=" in raw:
        part = raw.split("fid=", 1)[1].split("&", 1)[0]
        return part.strip()
    return raw


def run_json(cmd: List[str], timeout: int = 120) -> Dict[str, Any]:
    proc = subprocess.run(cmd, text=True, capture_output=True, timeout=timeout, encoding="utf-8", errors="replace")
    stdout = proc.stdout.strip()
    if proc.returncode != 0:
        raise SystemExit(json.dumps({
            "success": False,
            "error": "command failed",
            "exitCode": proc.returncode,
            "command": cmd[:3],
            "stdout": stdout[-2000:],
            "stderr": proc.stderr.strip()[-2000:],
        }, ensure_ascii=False, indent=2))
    try:
        data = json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise SystemExit(json.dumps({
            "success": False,
            "error": f"invalid JSON from command: {exc}",
            "command": cmd[:3],
            "stdout": stdout[-2000:],
        }, ensure_ascii=False, indent=2))
    if data.get("success") is False:
        raise SystemExit(json.dumps(data, ensure_ascii=False, indent=2))
    return data


def fetch_markdown(cli: str, file_id: str, url: str, profile: str) -> str:
    cmd = [cli, "doc", "+markdown-content", "--format", "json"]
    if profile:
        cmd.extend(["--profile", profile])
    if url:
        cmd.extend(["--url", url])
    else:
        cmd.extend(["--file-id", file_id])
    data = run_json(cmd)
    content = data.get("data", {}).get("data")
    if not isinstance(content, str):
        raise SystemExit("markdown-content response missing data.data string")
    return normalize_text(content)


def fetch_xml(cli: str, file_id: str, url: str, profile: str) -> str:
    cmd = [cli, "doc", "+xml-content", "--format", "json"]
    if profile:
        cmd.extend(["--profile", profile])
    if url:
        cmd.extend(["--url", url])
    else:
        cmd.extend(["--file-id", file_id])
    data = run_json(cmd)
    content = data.get("data", {}).get("data")
    if not isinstance(content, str):
        raise SystemExit("xml-content response missing data.data string")
    return normalize_text(content)


def xml_code_blocks(xml_text: str) -> List[Dict[str, str]]:
    opening_count = len(CODE_ELEMENT_OPEN_RE.findall(xml_text))
    closing_count = len(CODE_ELEMENT_CLOSE_RE.findall(xml_text))
    matches = list(CODE_ELEMENT_RE.finditer(xml_text))
    if opening_count != closing_count or len(matches) != opening_count:
        raise ValueError(
            "document XML contains malformed codeblock or mermaid elements "
            f"(open={opening_count}, close={closing_count}, parsed={len(matches)})"
        )

    blocks: List[Dict[str, str]] = []
    for match in matches:
        element_type = match.group("tag").lower()
        language_match = LANGUAGE_ATTR_RE.search(match.group("attrs"))
        language = html.unescape(language_match.group("value")).strip() if language_match else ""
        element_text = match.group("body")
        if element_type == "mermaid":
            language = "mermaid"
            element_text = html.unescape(element_text)
        else:
            try:
                element = ET.fromstring(match.group(0))
                element_text = "".join(element.itertext())
                language = (element.attrib.get("language") or language).strip()
            except ET.ParseError:
                # Some documents contain XML-like fragments with bare ampersands.
                # Decode the isolated code body without parsing unrelated nodes.
                element_text = html.unescape(element_text)
        blocks.append({
            "language": language,
            "text": normalize_text(element_text),
        })
    return blocks


def is_fence_close(line: str, marker: str) -> bool:
    stripped = line.strip()
    return len(stripped) >= len(marker) and set(stripped) == {marker[0]}


def reconcile_fenced_code_from_xml(markdown: str, xml_text: str) -> Tuple[str, Dict[str, Any]]:
    normalized = normalize_text(markdown)
    lines = normalized.split("\n")
    blocks = xml_code_blocks(xml_text)
    output_lines: List[str] = []
    block_index = 0
    line_index = 0

    while line_index < len(lines):
        line = lines[line_index]
        opening = FENCE_OPEN_RE.match(line)
        if not opening:
            output_lines.append(line)
            line_index += 1
            continue

        marker = opening.group("fence")
        close_index = line_index + 1
        while close_index < len(lines) and not is_fence_close(lines[close_index], marker):
            close_index += 1
        if close_index >= len(lines):
            raise ValueError(f"Markdown fence opened on line {line_index + 1} is not closed")
        if block_index >= len(blocks):
            raise ValueError("Markdown contains more fenced code blocks than document XML")

        xml_block = blocks[block_index]
        markdown_language = opening.group("info").strip().split(maxsplit=1)[0] if opening.group("info").strip() else ""
        xml_language = xml_block["language"]
        if markdown_language and xml_language and markdown_language.lower() != xml_language.lower():
            raise ValueError(
                f"code block {block_index + 1} language mismatch: Markdown={markdown_language}, XML={xml_language}"
            )

        output_lines.append(line)
        body = xml_block["text"]
        body_lines = body.split("\n") if body else []
        if body_lines and body_lines[-1] == "":
            body_lines.pop()
        output_lines.extend(body_lines)
        output_lines.append(lines[close_index])
        block_index += 1
        line_index = close_index + 1

    if block_index != len(blocks):
        raise ValueError(
            f"document XML contains {len(blocks)} code blocks but Markdown contains {block_index} fenced blocks"
        )

    reconciled = "\n".join(output_lines)
    return reconciled, {
        "codeBlockCount": block_index,
        "corrected": reconciled != normalized,
        "source": "xml",
    }


def fetch_document_markdown(cli: str, file_id: str, url: str, profile: str) -> str:
    markdown = fetch_markdown(cli, file_id, url, profile)
    xml_text = fetch_xml(cli, file_id, url, profile)
    try:
        reconciled, _ = reconcile_fenced_code_from_xml(markdown, xml_text)
    except ValueError as exc:
        raise SystemExit(json.dumps({
            "success": False,
            "error": "code block reconciliation failed",
            "message": str(exc),
            "hint": "do not push; inspect markdown-content and xml-content code block counts and order",
        }, ensure_ascii=False, indent=2)) from exc
    normalized_tables = normalize_platform_table_cell_breaks(reconciled)
    return normalize_attachment_image_urls(normalized_tables, file_id or extract_fid(url))


def default_state_path(local: Path) -> Path:
    return local.with_suffix(local.suffix + ".wiki-sync.json")


def state_path(args: argparse.Namespace) -> Path:
    if args.state:
        return Path(args.state).expanduser()
    return default_state_path(Path(args.local).expanduser())


def base_path_for(local: Path, state: Path) -> Path:
    return state.parent / ".wiki-sync" / f"{local.name}.base.md"


def push_artifact_dir(local: Path, state: Path) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    return state.parent / ".wiki-sync" / "push-history" / f"{local.name}-{stamp}"


def load_state(path: Path) -> Dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"sync state not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if data.get("version") != STATE_VERSION:
        raise SystemExit(f"unsupported sync state version: {data.get('version')}")
    return data


def save_state(path: Path, data: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def output(payload: Dict[str, Any]) -> int:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload.get("success", True) else int(payload.get("exitCode", 1))


def common_identity(args: argparse.Namespace, state: Optional[Dict[str, Any]] = None) -> Tuple[str, str]:
    url = getattr(args, "url", "") or (state or {}).get("url", "")
    file_id = getattr(args, "file_id", "") or (state or {}).get("fileId", "") or extract_fid(url)
    if not file_id and not url:
        raise SystemExit("--url or --file-id is required")
    return file_id, url


def cmd_export(args: argparse.Namespace) -> int:
    local = Path(args.local).expanduser()
    state_file = state_path(args)
    if local.exists() and not args.overwrite:
        return output({"success": False, "exitCode": 2, "error": f"local file exists: {local}", "hint": "use --overwrite to replace it"})
    cli = find_cli(args.cli)
    file_id, url = common_identity(args)
    remote = fetch_document_markdown(cli, file_id, url, args.profile)
    base = base_path_for(local, state_file)
    write_text(local, remote)
    write_text(base, remote)
    state = {
        "version": STATE_VERSION,
        "profile": args.profile,
        "url": url,
        "fileId": file_id or extract_fid(url),
        "local": str(local),
        "base": str(base),
        "baseSha256": comparison_sha(remote),
        "exportedAt": now_iso(),
        "updatedAt": now_iso(),
    }
    save_state(state_file, state)
    return output({
        "success": True,
        "action": "export",
        "local": str(local),
        "state": str(state_file),
        "base": str(base),
        "sha256": state["baseSha256"],
        "comparison": "wiki-canonical",
    })


def compute_status(args: argparse.Namespace) -> Dict[str, Any]:
    local = Path(args.local).expanduser()
    state_file = state_path(args)
    state = load_state(state_file)
    cli = find_cli(args.cli)
    file_id, url = common_identity(args, state)
    base = Path(state["base"]).expanduser()
    if not local.exists():
        raise SystemExit(f"local file not found: {local}")
    if not base.exists():
        raise SystemExit(f"base file not found: {base}")
    local_text = read_text(local)
    base_text = read_text(base)
    remote_text = fetch_document_markdown(cli, file_id, url, state.get("profile", "") or args.profile)
    local_sha = comparison_sha(local_text)
    base_sha = comparison_sha(base_text)
    remote_sha = comparison_sha(remote_text)
    local_matches_base, local_mode = compare_markdown(base_text, local_text)
    remote_matches_base, remote_mode = compare_markdown(base_text, remote_text)
    local_changed = not local_matches_base
    remote_changed = not remote_matches_base
    return {
        "success": True,
        "action": "status",
        "fileId": file_id,
        "local": str(local),
        "state": str(state_file),
        "localChanged": local_changed,
        "remoteChanged": remote_changed,
        "conflict": local_changed and remote_changed,
        "baseSha256": base_sha,
        "localSha256": local_sha,
        "remoteSha256": remote_sha,
        "comparison": "tiered",
        "localComparisonMode": local_mode,
        "remoteComparisonMode": remote_mode,
    }


def cmd_status(args: argparse.Namespace) -> int:
    return output(compute_status(args))


def cmd_pull(args: argparse.Namespace) -> int:
    status = compute_status(args)
    if status["localChanged"] and not args.force:
        status.update({"success": False, "exitCode": 3, "error": "local file has changes; use --force to overwrite"})
        return output(status)
    local = Path(args.local).expanduser()
    state_file = state_path(args)
    state = load_state(state_file)
    cli = find_cli(args.cli)
    file_id, url = common_identity(args, state)
    remote = fetch_document_markdown(cli, file_id, url, state.get("profile", "") or args.profile)
    base = Path(state["base"]).expanduser()
    write_text(local, remote)
    write_text(base, remote)
    state["baseSha256"] = comparison_sha(remote)
    state["updatedAt"] = now_iso()
    save_state(state_file, state)
    return output({"success": True, "action": "pull", "local": str(local), "state": str(state_file), "sha256": state["baseSha256"]})


def write_temp_markdown(text: str) -> Path:
    fd, name = tempfile.mkstemp(prefix="wiki-md-sync-", suffix=".md")
    os.close(fd)
    path = Path(name)
    write_text(path, text)
    return path


def markdown_overwrite(cli: str, file_id: str, local: Path, profile: str, dry_run: bool) -> dict:
    cmd = [cli, "doc", "+markdown-overwrite", "--file-id", file_id, "--content-file", str(local), "--format", "json"]
    if profile:
        cmd.extend(["--profile", profile])
    cmd.append("--dry-run" if dry_run else "--yes")
    return run_json(cmd, timeout=180)


def verify_remote_after_push(cli: str, file_id: str, profile: str, expected: str) -> Dict[str, Any]:
    errors: List[str] = []
    remote = ""
    mode = "readback-unavailable"
    attachment_protection = attachment_protection_report(expected, "")
    for attempt, delay in enumerate(READBACK_DELAYS, start=1):
        if delay:
            time.sleep(delay)
        try:
            remote = fetch_document_markdown(cli, file_id, "", profile)
        except SystemExit as exc:
            errors.append(str(exc))
            continue
        verified, mode = compare_markdown(expected, remote)
        attachment_protection = attachment_protection_report(expected, remote)
        if verified and attachment_protection["safe"]:
            return {
                "verified": True,
                "mode": mode,
                "remote": remote,
                "attempts": attempt,
                "errors": errors,
                "attachmentProtection": attachment_protection,
            }
        if not attachment_protection["safe"]:
            mode = "attachment-loss"
    return {
        "verified": False,
        "mode": mode,
        "remote": remote,
        "attempts": len(READBACK_DELAYS),
        "errors": errors,
        "attachmentProtection": attachment_protection,
    }


def save_verification_report(directory: Path, expected: str, actual: str, verification: Dict[str, Any]) -> Path:
    expected_lines = normalize_text(expected).splitlines()
    actual_lines = normalize_text(actual).splitlines()
    diff = list(difflib.unified_diff(expected_lines, actual_lines, fromfile="local-pushed.md", tofile="remote-after.md", lineterm=""))
    max_diff_lines = 500
    report = {
        "verified": verification["verified"],
        "verificationMode": verification["mode"],
        "verificationExplanation": verification_explanation(verification["mode"]),
        "attempts": verification["attempts"],
        "readbackErrors": verification["errors"],
        "localSha256": comparison_sha(expected),
        "remoteSha256": comparison_sha(actual) if actual else "",
        "platformSemanticLocalSha256": sha256_text(platform_semantic_text(expected)),
        "platformSemanticRemoteSha256": sha256_text(platform_semantic_text(actual)) if actual else "",
        "contentEquivalentLocalSha256": sha256_text(content_equivalent_text(expected)),
        "contentEquivalentRemoteSha256": sha256_text(content_equivalent_text(actual)) if actual else "",
        "normalizationSummary": normalization_summary(expected, actual),
        "diff": diff[:max_diff_lines],
        "diffTruncated": len(diff) > max_diff_lines,
    }
    report_path = directory / "verification-diff.json"
    write_text(report_path, json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    return report_path


def cmd_push(args: argparse.Namespace) -> int:
    status = compute_status(args)
    if status["conflict"] and not args.force:
        status.update({"success": False, "exitCode": 4, "error": "remote changed since export; pull or use --force before pushing"})
        return output(status)
    if not status["localChanged"] and not args.force:
        status.update({"action": "push", "pushed": False, "message": "no local changes"})
        return output(status)

    local = Path(args.local).expanduser()
    state_file = state_path(args)
    state = load_state(state_file)
    cli = find_cli(args.cli)
    file_id, _ = common_identity(args, state)
    profile = state.get("profile", "") or args.profile
    pushed_text = read_text(local)
    remote_before = fetch_document_markdown(cli, file_id, "", profile)
    image_protection = attachment_protection_report(remote_before, pushed_text)
    if not image_protection["safe"]:
        return output({
            "success": False,
            "exitCode": 5,
            "action": "push",
            "pushed": False,
            "requiresImagePreservation": True,
            "error": "push would remove or reorder existing attachment references",
            "hint": (
                "restore the original attachment links in their original order; "
                "platform-mutated URLs are normalized automatically"
            ),
            "status": status,
            "imageProtection": image_protection,
        })

    write_policy_violations = validate_markdown_write(pushed_text)
    if write_policy_violations:
        return output({
            "success": False,
            "exitCode": 7,
            "action": "push",
            "pushed": False,
            "requiresMarkdownRewrite": True,
            "error": "local Markdown contains formats that are not supported for document writes",
            "hint": (
                "replace ordinary Markdown links with standalone raw URLs, replace inline code with plain text "
                "or fenced code blocks, and use Toca attachment download URLs for Markdown images"
            ),
            "status": status,
            "violations": write_policy_violations,
        })

    dry_run = args.dry_run or not args.yes
    preview = markdown_overwrite(cli, file_id, local, profile, dry_run=True)
    if dry_run:
        return output({
            "success": True,
            "action": "push",
            "dryRun": True,
            "requiresYes": True,
            "status": status,
            "imageProtection": image_protection,
            "request": preview.get("data", {}).get("request", preview.get("data")),
        })

    artifacts = push_artifact_dir(local, state_file)
    remote_before_path = artifacts / "remote-before.md"
    local_pushed_path = artifacts / "local-pushed.md"
    write_text(remote_before_path, remote_before)
    write_text(local_pushed_path, pushed_text)

    result = markdown_overwrite(cli, file_id, local, profile, dry_run=False)
    verification = verify_remote_after_push(cli, file_id, profile, pushed_text)
    remote_after = verification["remote"]
    verified = verification["verified"]
    remote_after_path = artifacts / "remote-after.md"
    if remote_after:
        write_text(remote_after_path, remote_after)
    report_path = save_verification_report(artifacts, pushed_text, remote_after, verification)

    if remote_after:
        base = Path(state["base"]).expanduser()
        write_text(base, remote_after)
        state["baseSha256"] = comparison_sha(remote_after)
        state["updatedAt"] = now_iso()
        state["lastPushRequestId"] = result.get("data", {}).get("requestId", "")
        state["lastPushVerification"] = "verified" if verified else "needs_review"
        state["lastPushArtifacts"] = str(artifacts)
        save_state(state_file, state)
    return output({
        "success": True,
        "action": "push",
        "pushed": True,
        "writeSucceeded": True,
        "verified": verified,
        "syncStatus": "synced" if verified else "written_needs_review",
        "requiresReview": not verified,
        "verificationMode": verification["mode"],
        "verificationExplanation": verification_explanation(verification["mode"]),
        "verificationAttempts": verification["attempts"],
        "readbackErrors": verification["errors"],
        "imageProtectionBeforeWrite": image_protection,
        "imageProtectionAfterWrite": verification["attachmentProtection"],
        "state": str(state_file),
        "requestId": result.get("data", {}).get("requestId", ""),
        "localSha256": comparison_sha(pushed_text),
        "remoteSha256": comparison_sha(remote_after) if remote_after else "",
        "comparison": verification["mode"],
        "localNormalizedToRemote": False,
        "localPreserved": True,
        "message": "write and readback verified" if verified else "overwrite succeeded; review verificationReport before further writes and do not retry automatically",
        "artifacts": {
            "directory": str(artifacts),
            "remoteBefore": str(remote_before_path),
            "localPushed": str(local_pushed_path),
            "remoteAfter": str(remote_after_path) if remote_after else "",
            "verificationReport": str(report_path),
        },
    })


def add_common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--profile", default="")
    p.add_argument("--cli", default="")
    p.add_argument("--state", default="")
    p.add_argument("--local", required=True)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Sync a wiki document with a local Markdown file")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("export", help="export wiki Markdown to a local file and create sync state")
    add_common(p)
    p.add_argument("--url", default="")
    p.add_argument("--file-id", default="")
    p.add_argument("--overwrite", action="store_true")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("status", help="compare local, exported base, and remote wiki Markdown")
    add_common(p)
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("pull", help="refresh local Markdown from wiki when local has no changes")
    add_common(p)
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_pull)

    p = sub.add_parser("push", help="push local Markdown back to wiki with conflict checks")
    add_common(p)
    p.add_argument("--yes", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_push)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
