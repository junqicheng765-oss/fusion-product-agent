#!/usr/bin/env python3
"""Persist bounded receipts for static file checks during interrupted task recovery.

This helper is called explicitly by the Skill; it does not intercept host tools.
It writes only .product-runtime/resume-checks.json under the authorized task root.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile


def bounded(value, name, maximum):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum:
        raise ValueError(name + ' must be nonempty and at most ' + str(maximum) + ' characters')
    return value


def within(root, relative):
    path = Path(relative)
    if path.is_absolute():
        raise ValueError('paths must be relative to the task root')
    target = (root / path).resolve()
    if not target.is_relative_to(root):
        raise ValueError('path escapes task root')
    return target


def snapshots(root, files, state_path):
    if not files or len(files) > 16:
        raise ValueError('select 1 to 16 source/requirement files for this check')
    result = {}
    for name in sorted(set(files)):
        path = within(root, name)
        if path == state_path or not path.is_file():
            raise ValueError('source must be an existing file other than the receipt store')
        digest = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(chunk)
        result[str(path.relative_to(root))] = digest.hexdigest()
    return result


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd, temporary = tempfile.mkstemp(prefix='.resume-', dir=path.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as stream:
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def operate(root, command, key=None, files=None, method=None, next_action=None,
            outcome=None, exit_code=None, summary=None, handle=None):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('task root must be a directory')
    path = within(root, '.product-runtime/resume-checks.json')
    data = json.loads(path.read_text()) if path.exists() else {
        'schema': 1, 'root': str(root), 'checks': {}}
    if data.get('schema') != 1 or data.get('root') != str(root) or not isinstance(data.get('checks'), dict):
        raise ValueError('invalid or foreign receipt store; do not overwrite it')
    checks = data['checks']
    if command == 'status':
        if key is None:
            return {'action': 'status', 'checks': {k: {'state': v['state'], 'attempts': v['attempts']}
                                                  for k, v in checks.items()}}
        if key not in checks:
            return {'action': 'missing', 'key': key}
        return {'action': 'status', 'key': key, 'receipt': checks[key]}
    bounded(key, 'key', 120)
    old = checks.get(key)
    if command == 'prepare':
        bounded(method, 'method', 300)
        bounded(next_action, 'next-action', 600)
        # A pending call may be a live writer. Inspect its handle before any reissue,
        # even if source files have changed while the call was running.
        if old and old['state'] == 'pending':
            return {'action': 'wait_existing', 'key': key, 'handle': old['handle'],
                    'next_action': 'Resolve this existing call before issuing a replacement.'}
        source = snapshots(root, files, path)
        fingerprint = hashlib.sha256(json.dumps([source, method], sort_keys=True).encode()).hexdigest()
        same = old is not None and old['fingerprint'] == fingerprint
        if same and old['state'] == 'observed':
            return {'action': 'reuse', 'key': key, 'receipt': old,
                    'scope': 'Static file inspection only; not dynamic verification or approval.'}
        attempts = old['attempts'] if same else 0
        if attempts >= 2:
            return {'action': 'stop_no_progress', 'key': key, 'receipt': old,
                    'next_action': 'Save current state and a recovery entry; end the repeated check.'}
        checks[key] = {'fingerprint': fingerprint, 'files': source, 'method': method,
                       'state': 'prepared', 'attempts': attempts + 1, 'next_action': next_action}
        save(path, data)
        return {'action': 'run_check', 'key': key, 'attempt': attempts + 1,
                'next_action': next_action}
    if old is None or old['state'] not in ('prepared', 'pending'):
        raise ValueError('prepare a check before recording its running or terminal result')
    if command == 'pending':
        old.update(state='pending', handle=bounded(handle, 'handle', 200))
    elif command == 'finish':
        if outcome not in ('observed', 'failed', 'unknown'):
            raise ValueError('outcome must be observed, failed, or unknown')
        bounded(summary, 'summary', 1600)
        bounded(next_action, 'next-action', 600)
        if outcome == 'observed' and exit_code is None:
            raise ValueError('observed requires an actual terminal exit code')
        try:
            source = snapshots(root, list(old['files']), path)
        except (ValueError, OSError):
            source = None
        # A late result about a previous file version is not a current receipt.
        if source != old['files']:
            old.update(state='stale', summary=summary, next_action=next_action)
        else:
            old.update(state=outcome, exit_code=exit_code, summary=summary, next_action=next_action)
        old.pop('handle', None)
    else:
        raise ValueError('unknown command')
    save(path, data)
    return {'action': 'recorded', 'key': key, 'receipt': old}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True)
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('status', 'prepare', 'pending', 'finish'):
        sub = commands.add_parser(name)
        sub.add_argument('--key', required=name != 'status')
        if name == 'prepare':
            sub.add_argument('--files', nargs='+', required=True)
            sub.add_argument('--method', required=True)
            sub.add_argument('--next-action', required=True)
        elif name == 'pending':
            sub.add_argument('--handle', required=True)
        elif name == 'finish':
            sub.add_argument('--outcome', choices=('observed', 'failed', 'unknown'), required=True)
            sub.add_argument('--exit-code', type=int)
            sub.add_argument('--summary', required=True)
            sub.add_argument('--next-action', required=True)
    try:
        print(json.dumps(operate(**vars(parser.parse_args())), ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.exit(2, 'resume guard: ' + str(error) + '\n')


if __name__ == '__main__':
    main()
