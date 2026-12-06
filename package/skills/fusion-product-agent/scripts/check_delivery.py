#!/usr/bin/env python3
"""Check declared delivery references and static delivery gates; never certifies semantics or user approval."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

VALID_KINDS = {'proposal', 'prd', 'copy_baseline', 'demo', 'design', 'check_record', 'handoff', 'other'}
COPY_ID_RE = re.compile(r'\bCOPY-[A-Za-z0-9][A-Za-z0-9_-]*\b')
BANNED_DEMO_COPY = (
    '此Demo展示', '本Demo展示', '点击体验流程', '点击体验此流程',
    '这里模拟', '仅供演示', '测试标题1', 'lorem ipsum', '[todo]', 'tbd',
)


def _read_utf8(path):
    if path is None or not path.is_file():
        return None
    try:
        return path.read_text(encoding='utf-8')
    except (UnicodeDecodeError, OSError):
        return None


def check(data, root):
    root = Path(root).resolve()
    errors, warnings = [], []
    if data.get('schema_version') != 1:
        errors.append('schema_version must be 1')
    rules, artifacts = {}, {}
    for collection, index in [('rules', rules), ('artifacts', artifacts)]:
        rows = data.get(collection)
        if not isinstance(rows, list):
            errors.append(collection + ' must be a list')
            continue
        for row in rows:
            if not isinstance(row, dict) or not isinstance(row.get('id'), str) or not row['id']:
                errors.append(collection + ' entry needs a nonempty id')
                continue
            rid = row['id']
            if rid in index:
                errors.append('duplicate ' + collection + ' id: ' + rid)
            index[rid] = row

    def local_path(value, label, expected_hash=None):
        if not isinstance(value, str) or not value:
            errors.append(label + ': nonempty local path required')
            return None
        if urlsplit(value).scheme:
            errors.append(label + ': local path required; external links need manual evidence')
            return None
        target = (root / value).resolve()
        if not target.is_relative_to(root):
            errors.append(label + ': path escapes project')
            return None
        if not target.is_file():
            errors.append(label + ': missing file ' + value)
            return None
        if expected_hash is not None and hashlib.sha256(target.read_bytes()).hexdigest() != expected_hash:
            errors.append(label + ': content hash changed ' + value)
        return target

    for rid, rule in rules.items():
        if not isinstance(rule.get('version'), str) or not rule['version']:
            errors.append(rid + ': rule version required')
        local_path(rule.get('source'), rid + ' source', rule.get('source_sha256'))
        if not rule.get('source_sha256'):
            warnings.append(rid + ': no source hash; unchanged version cannot prove unchanged content')
        if rule.get('status') not in ['confirmed', 'delegated', 'proposed']:
            errors.append(rid + ': status must be confirmed, delegated or proposed')
        if rule.get('status') in ['confirmed', 'delegated']:
            local_path(rule.get('decision_evidence'), rid + ' decision_evidence')

    done_targets = {}
    proposals = []
    copy_baselines = []
    baseline_copy_ids = set()

    for aid, artifact in artifacts.items():
        status = artifact.get('status')
        if status not in ['done', 'draft', 'blocked', 'not_applicable']:
            errors.append(aid + ': invalid artifact status')
        if not isinstance(artifact.get('required'), bool):
            errors.append(aid + ': required must be boolean')
        kind = artifact.get('kind')
        if kind is not None and kind not in VALID_KINDS:
            errors.append(aid + ': invalid artifact kind')
        if kind == 'proposal':
            if 'confirmed' in artifact and not isinstance(artifact['confirmed'], bool):
                errors.append(aid + ': confirmed must be boolean')
            proposals.append((aid, artifact))
        if status == 'not_applicable':
            if artifact.get('required'):
                errors.append(aid + ': required artifact cannot be not_applicable; resolve contract explicitly')
            if not artifact.get('reason'):
                errors.append(aid + ': not_applicable needs reason')
            continue
        if status == 'done':
            target = local_path(artifact.get('path'), aid, artifact.get('sha256'))
            if target is not None:
                done_targets[aid] = target
                if kind == 'copy_baseline':
                    text = _read_utf8(target)
                    defined = set(COPY_ID_RE.findall(text)) if text is not None else set()
                    if text is not None and not defined:
                        warnings.append(aid + ': copy_baseline defines no COPY-* ids')
                    baseline_copy_ids |= defined
                    if 'require_all_used' in artifact and not isinstance(artifact['require_all_used'], bool):
                        errors.append(aid + ': require_all_used must be boolean')
                    copy_baselines.append((aid, artifact, defined))
        elif artifact.get('required'):
            errors.append(aid + ': required artifact not done')
        covered = artifact.get('covers', {})
        if not isinstance(covered, dict):
            errors.append(aid + ': covers must map rule ids to versions')
            continue
        for rid, version in covered.items():
            if rid not in rules:
                errors.append(aid + ': unknown rule ' + rid)
            elif version != rules[rid].get('version'):
                errors.append(aid + ': stale rule reference ' + rid)
            elif artifact.get('required') and rules[rid].get('status') == 'proposed':
                errors.append(aid + ': required delivery depends on proposed rule ' + rid)
        if status == 'done' and not covered:
            warnings.append(aid + ': no rule coverage declared; manual review needed')

    used_copy_ids = set()
    has_copy_baseline = bool(copy_baselines)

    for aid, artifact in artifacts.items():
        if artifact.get('status') != 'done':
            continue
        kind = artifact.get('kind')
        target = done_targets.get(aid)

        if kind == 'prd':
            has_evidence = 'proposal_decision_evidence' in artifact and artifact['proposal_decision_evidence'] is not None
            if has_evidence:
                local_path(artifact.get('proposal_decision_evidence'), aid + ' proposal_decision_evidence')
            if 'proposal_confirmed' in artifact and not isinstance(artifact['proposal_confirmed'], bool):
                errors.append(aid + ': proposal_confirmed must be boolean')
            elif artifact.get('proposal_confirmed') is False:
                errors.append(aid + ': detailed PRD cannot be done before proposal is confirmed')
            if any(p.get('status') != 'done' or p.get('confirmed') is False for _, p in proposals):
                errors.append(aid + ': detailed PRD cannot be done while proposal is unconfirmed or incomplete')
            if not has_evidence and artifact.get('proposal_confirmed') is not True:
                errors.append(aid + ': detailed PRD requires proposal_confirmed=true or proposal_decision_evidence')

        if has_copy_baseline and kind != 'copy_baseline':
            if 'copy_ids' in artifact:
                declared = artifact['copy_ids']
                if not isinstance(declared, list) or not all(isinstance(x, str) and x for x in declared):
                    errors.append(aid + ': copy_ids must be a list of nonempty strings')
                else:
                    used_copy_ids.update(declared)
                    unknown = sorted(set(declared) - baseline_copy_ids)
                    if unknown:
                        errors.append(aid + ': unknown COPY id(s) not in copy_baseline: ' + ', '.join(unknown))
            verify_refs = artifact.get('verify_copy_refs')
            if verify_refs is not None and not isinstance(verify_refs, bool):
                errors.append(aid + ': verify_copy_refs must be boolean')
            should_scan = (verify_refs is True) or (kind in ('prd', 'demo', 'design', 'handoff') and verify_refs is not False)
            if should_scan and target is not None:
                text = _read_utf8(target)
                if text is not None:
                    refs = set(COPY_ID_RE.findall(text))
                    used_copy_ids |= refs
                    orphan = sorted(refs - baseline_copy_ids)
                    if orphan:
                        errors.append(aid + ': orphan COPY id(s) not in copy_baseline: ' + ', '.join(orphan))

        check_demo = artifact.get('check_demo_copy')
        if check_demo is not None and not isinstance(check_demo, bool):
            errors.append(aid + ': check_demo_copy must be boolean')
        if (kind == 'demo' or check_demo is True) and check_demo is not False and target is not None:
            text = _read_utf8(target)
            if text is not None:
                lowered = text.lower()
                hits = [phrase for phrase in BANNED_DEMO_COPY if phrase.lower() in lowered]
                if hits:
                    errors.append(aid + ': formal Demo contains banned meta/placeholder copy: ' + ', '.join(hits))

    for aid, artifact, defined in copy_baselines:
        if artifact.get('require_all_used') is True and defined:
            unused = sorted(defined - used_copy_ids)
            if unused:
                errors.append(aid + ': unused COPY id(s) in copy_baseline: ' + ', '.join(unused))

    if not artifacts:
        errors.append('at least one artifact required')
    return {
        'reference_check_passed': not errors,
        'errors': errors,
        'warnings': warnings,
        'limits': (
            'Checks declared local files, ids, decision-evidence existence, rule-version references, '
            'and optional static PRD-gate, COPY-id baseline coverage and Demo meta-copy scans. '
            'Does not prove coverage completeness, semantic consistency, authenticity, usability or production capability.'
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--root', type=Path, help='Project root; defaults to manifest parent')
    args = parser.parse_args()
    root = (args.root or args.manifest.parent).resolve()
    try:
        data = json.loads(args.manifest.read_text(encoding='utf-8'))
        if not isinstance(data, dict):
            raise ValueError('manifest must be an object')
        result = check(data, root)
    except (ValueError, OSError, TypeError) as exc:
        result = {'reference_check_passed': False, 'errors': [str(exc)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result['reference_check_passed'] else 2


if __name__ == '__main__':
    raise SystemExit(main())
