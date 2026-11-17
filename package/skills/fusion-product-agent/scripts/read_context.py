#!/usr/bin/env python3
"""Read a bounded Markdown selection without loading history into model context.

Read-only; ATX headings outside fenced code blocks are supported. SHA-256 is
for the selected text, not proof that the caller still has that text loaded.
--max-bytes bounds the content or outline payload, not JSON metadata or tokens.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True


def headings(text):
    result = []
    fence_char, fence_size = None, 0
    for line_number, line in enumerate(text.splitlines(keepends=True), 1):
        fence = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line.rstrip('\r\n'))
        if fence_char:
            if (fence and fence.group(1)[0] == fence_char
                    and len(fence.group(1)) >= fence_size
                    and not fence.group(2).strip()):
                fence_char, fence_size = None, 0
            continue
        if fence:
            fence_char, fence_size = fence.group(1)[0], len(fence.group(1))
            continue
        match = re.match(r'^ {0,3}(#{1,6})(?:[ \t]+(.*?)|[ \t]*)$', line.rstrip('\r\n'))
        if match:
            title = re.sub(r'[ \t]+#+[ \t]*$', '', match.group(2) or '').strip()
            result.append({'title': title, 'level': len(match.group(1)), 'line': line_number})
    return result


def bounded_outline(items, limit):
    visible = []
    for item in items:
        if len(json.dumps(visible + [item], ensure_ascii=False).encode('utf-8')) > limit:
            break
        visible.append(item)
    return {'headings': visible, 'omitted_headings': len(items) - len(visible)}


def read_context(root, filename, section=None, occurrence=None, outline=False,
                 max_bytes=12000, if_sha256=None):
    if max_bytes < 256:
        raise ValueError('max-bytes must be at least 256')
    root = Path(root).resolve(strict=True)
    relative = Path(filename)
    if relative.is_absolute():
        raise ValueError('file must be relative to the authorized root')
    target = (root / relative).resolve(strict=True)
    if not root.is_dir() or not target.is_relative_to(root) or not target.is_file():
        raise ValueError('file must stay inside the authorized root')
    raw = target.read_bytes()
    text = raw.decode('utf-8-sig')
    items = headings(text)
    result = {'path': str(target.relative_to(root)), 'file_bytes': len(raw),
              'file_sha256': hashlib.sha256(raw).hexdigest()}
    if occurrence is not None and (section is None or occurrence < 1):
        raise ValueError('occurrence requires a section and a positive number')
    if outline:
        if section is not None:
            raise ValueError('outline and section are mutually exclusive')
        return dict(result, status='outline', **bounded_outline(items, max_bytes))
    lines = text.splitlines(keepends=True)
    start, end = 0, len(lines)
    if section is not None:
        matches = [h for h in items if h['title'] == section]
        if not matches:
            raise ValueError('section not found; inspect the ATX heading outline first')
        if len(matches) > 1 and occurrence is None:
            raise ValueError('section is ambiguous; use occurrence; matching lines: '
                             + ', '.join(str(h['line']) for h in matches))
        index = (occurrence or 1) - 1
        if index >= len(matches):
            raise ValueError('section occurrence is out of range')
        chosen = matches[index]
        start = chosen['line'] - 1
        for h in items:
            if h['line'] > chosen['line'] and h['level'] <= chosen['level']:
                end = h['line'] - 1
                break
    content = ''.join(lines[start:end])
    encoded = content.encode('utf-8')
    digest = hashlib.sha256(encoded).hexdigest()
    result.update(sha256=digest, selected_bytes=len(encoded),
                  selection={'section': section, 'occurrence': occurrence,
                             'line_start': start + 1, 'line_end': end})
    if if_sha256 == digest:
        return dict(result, status='unchanged')
    if len(encoded) > max_bytes:
        relevant = [h for h in items if start < h['line'] <= end]
        return dict(result, status='too_large',
                    next_action='Select a smaller section or explicitly increase max-bytes; no content was emitted.',
                    **bounded_outline(relevant, max_bytes))
    return dict(result, status='ok', content=content)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True)
    parser.add_argument('--file', required=True)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--section')
    modes.add_argument('--outline', action='store_true')
    parser.add_argument('--occurrence', type=int)
    parser.add_argument('--max-bytes', type=int, default=12000)
    parser.add_argument('--if-sha256')
    args = parser.parse_args()
    try:
        result = read_context(args.root, args.file, args.section, args.occurrence,
                              args.outline, args.max_bytes, args.if_sha256)
    except (OSError, ValueError, UnicodeError) as error:
        print(json.dumps({'status': 'error', 'error': str(error)}, ensure_ascii=False))
        return 2
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['status'] != 'too_large' else 3


if __name__ == '__main__':
    raise SystemExit(main())
