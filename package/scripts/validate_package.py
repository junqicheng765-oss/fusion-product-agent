#!/usr/bin/env python3
"""Offline structural/integrity validation for the standalone package."""
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL_REFERENCE = re.compile(r'技能\s+`([^`]+)`\s+内的\s+`([^`]+)`')


def skill_reference_errors(text, locations):
    """Validate logical references using host-selected Skill roots, not siblings."""
    errors = []
    for name, relative in SKILL_REFERENCE.findall(text):
        if name not in locations:
            errors.append('unknown Skill: ' + name)
            continue
        root = Path(locations[name]).resolve()
        path = unquote(urlsplit(relative).path)
        target = (root / path).resolve()
        if Path(path).is_absolute() or not target.is_relative_to(root) or not target.is_file():
            errors.append('invalid Skill resource: ' + name + '/' + relative)
    return errors


def validate():
    errors = []
    manifest = json.loads((ROOT / 'manifest.json').read_text(encoding='utf-8'))
    actual = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in ROOT.rglob('*') if p.is_file() and p.name != 'manifest.json'
              and '__pycache__' not in p.parts and not p.name.endswith('.pyc')}
    if actual != manifest['files']:
        errors.extend('missing/unexpected/changed: ' + name for name in sorted(set(actual) | set(manifest['files']))
                      if actual.get(name) != manifest['files'].get(name))
    runtime = ROOT / 'skills/fusion-product-agent'
    entry = (runtime / 'SKILL.md').read_text(encoding='utf-8')
    if not entry.startswith('---\nname: fusion-product-agent\n'):
        errors.append('main Skill frontmatter/name invalid')
    skills = list((ROOT / 'skills').glob('*/SKILL.md'))
    design_skills = {'fusion-design-core'}
    expected_skills = design_skills | {'fusion-product-agent', 'fusion-figma-workflow', 'tiexin-doc'}
    if {p.parent.name for p in skills} != expected_skills:
        errors.append('expected product entry, unified design core, bundled Figma execution and tiexin-doc Skills')
    for p in skills:
        if not p.read_text(encoding='utf-8').startswith('---\nname: ' + p.parent.name + '\n'):
            errors.append('Skill frontmatter/name invalid: ' + p.parent.name)
    metadata = json.loads((ROOT / '.codex-plugin/plugin.json').read_text(encoding='utf-8'))
    if metadata['name'] != manifest['name'] or metadata['version'] != manifest['version']:
        errors.append('plugin and manifest identities differ')
    frontmatter = re.match(r'^---\n(.*?)\n---\n', entry, re.DOTALL)
    version_match = (re.search(r'^\s*version:\s*"?([^"\n]+)"?\s*$', frontmatter.group(1), re.MULTILINE)
                     if frontmatter else None)
    if not version_match or version_match.group(1).strip() != manifest['version']:
        errors.append('main Skill frontmatter version differs from manifest')
    for entry_name in ('fusion-product-agent', 'fusion-design-core', 'fusion-figma-workflow'):
        size = len((ROOT / 'skills' / entry_name / 'SKILL.md').read_bytes())
        if size > 12000:
            errors.append(f'Skill entry exceeds 12000-byte default reader budget: {entry_name} ({size} bytes)')
    locations = {p.parent.name: p.parent for p in skills}
    logical_references = 0
    for p in ROOT.rglob('*.md'):
        text = p.read_text(encoding='utf-8')
        logical_references += len(SKILL_REFERENCE.findall(text))
        errors.extend(str(p.relative_to(ROOT)) + ': ' + error
                      for error in skill_reference_errors(text, locations))
        if '/Users/' in text or re.search(r'\[TODO\]|TODO:|TBD', text):
            errors.append(str(p.relative_to(ROOT)) + ': author path or scaffold marker')
        for raw in re.findall(r'\]\(([^\s)]+)\)', text):
            if raw in {'url', 'attachment-download-url'}:
                continue
            u = urlsplit(raw.strip('<>'))
            if u.scheme or u.netloc or not u.path:
                continue
            target = (p.parent / unquote(u.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(str(p.relative_to(ROOT)) + ': invalid local link ' + raw)
    provenance = json.loads((ROOT / 'provenance.json').read_text(encoding='utf-8'))
    design = json.loads((ROOT / 'design-source.json').read_text(encoding='utf-8'))
    ext_files = design.get('external_resources', {}).get('files')
    if not design.get('repository') or not design.get('commit') or not isinstance(ext_files, list) or not ext_files:
        errors.append('designer source provenance metadata invalid')
    figma = json.loads((ROOT / 'figma-source.json').read_text(encoding='utf-8'))
    if not figma.get('source') or not figma.get('repository'):
        errors.append('Figma execution source provenance metadata invalid')
    tiexin_source = json.loads((ROOT / 'tiexin-doc-source.json').read_text(encoding='utf-8'))
    tiexin_root = ROOT / tiexin_source['destination']
    if tiexin_source['name'] != 'tiexin-doc' or not tiexin_root.joinpath('SKILL.md').is_file():
        errors.append('tiexin-doc source or destination invalid')
    if not re.fullmatch(r'[0-9a-f]{64}', tiexin_source['artifact_sha256']):
        errors.append('tiexin-doc artifact digest invalid')
    expected_tiexin = tiexin_source['files']
    actual_tiexin = {k: v for k, v in actual.items() if k.startswith('skills/tiexin-doc/')}
    if expected_tiexin != actual_tiexin:
        errors.append('tiexin-doc website package inventory differs')
    for rel, expected in provenance['bundled_knowledge']['files'].items():
        p = ROOT / rel
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != expected:
            errors.append('bundled knowledge differs: ' + rel)
    model = runtime / 'knowledge/product-capability-model/standards'
    capabilities = [p for p in model.rglob('*.md') if re.fullmatch(r'P[1-7]-\d+\.md', p.name)]
    if len(capabilities) != 48:
        errors.append('expected 48 secondary capability definitions')
    digest_path = runtime / 'references/capability-digest.md'
    if not digest_path.is_file():
        errors.append('missing capability digest: references/capability-digest.md')
    else:
        digest_bytes = digest_path.read_bytes()
        if len(digest_bytes) > 12000:
            errors.append(f'capability digest exceeds 12000-byte default reader budget ({len(digest_bytes)} bytes)')
        digest_text = digest_bytes.decode('utf-8')
        missing_caps = [p.stem for p in capabilities if not re.search(rf'\b{re.escape(p.stem)}\b', digest_text)]
        if missing_caps:
            errors.append('capability digest missing capability IDs: ' + ', '.join(sorted(missing_caps)))
    return {'structural_check_passed': not errors, 'errors': errors,
            'files': len(actual), 'discoverable_skills': len(skills),
            'logical_skill_references': logical_references,
            'bundled_knowledge_files': len(provenance['bundled_knowledge']['files']),
            'capability_definitions': len(capabilities),
            'limits': 'Checks structure, local reference closure and byte integrity; does not prove product quality or host runtime discovery.'}


if __name__ == '__main__':
    result = validate()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['structural_check_passed'] else 2)
