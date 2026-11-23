#!/usr/bin/env python3
"""Import a fixed designer snapshot, preserving all assets and recording adaptations."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import shutil
import design_core_consolidation as consolidation
from design_execution_adapter import adapt_execution
from product_stage_adapter import adapt_product_stage
from local_refinement_adapter import bundled_resources, extensions, inventory, provenance, refine, source_record

COMMIT = '6dcc771bb7b5d0c5f4d2ca25fc13994af12c73a1'
MAPPING = {'design-thinking-os': 'fusion-design-core'}
# Preserve the pinned textual adaptation chain even though auxiliaries are no longer imported.
RENAMES = {**MAPPING, 'impeccable': 'fusion-design-impeccable',
           'ui-ux-pro-max': 'fusion-design-ui-ux-pro-max'}
ROOT = Path(__file__).resolve().parents[1]


def adapt(data, suffix, filename):
    if suffix not in ('.md', '.yaml', '.yml'):
        return data
    text = data.decode('utf-8')
    for old, new in RENAMES.items():
        text = re.sub(r'(?m)^name: ' + re.escape(old) + r'$', 'name: ' + new, text)
        text = text.replace('$' + old, '$' + new)
        text = text.replace('skills/' + old + '/', 'skills/' + new + '/')
    text = text.replace('$tc-product-agent', '$fusion-product-agent')
    text = text.replace('`jq-product-agent`', '`fusion-product-agent`')
    text = text.replace('`tc-product-agent`', '`fusion-product-agent`')
    text = text.replace('通过 tc-product-agent 插件', '通过 fusion-product-agent 插件')
    text = text.replace('## JQ Product Agent integration', '## Fusion Product Agent integration')
    text = text.replace('invokes this bundled Skill in D/E', 'invokes this bundled Skill for design work')
    text = adapt_execution(text, filename)
    if filename == 'SKILL.md' and 'name: fusion-design-core\n' in text:
        text += '\n\n## 同包集成说明\n\n本模块负责设计研究、交互、风格、素材、提示词和QA0专业判断；工具配置、目标绑定、Figma生成/精修与Dev Mode还原执行同包 [fusion-figma-workflow](../fusion-figma-workflow/SKILL.md)。初始化只读核对可先于视觉选择，实际制作仍遵守有效设计决定。工具名称不是能力或权限证明，不把自动安装描述当成全局配置授权。已有有效选择或委托直接复用，缺少外部工具不静默更换设计主稿。\n'
    return adapt_product_stage(text, filename).encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-repo', required=True, type=Path)
    args = parser.parse_args()
    # Validate curated resources before rewriting any imported files.
    resources = bundled_resources('skills/fusion-design-')
    support = consolidation.additions()
    files = []
    for old, new in MAPPING.items():
        prefix = 'plugins/tc-product-agent/skills/' + old + '/'
        names = subprocess.check_output(['git', '-C', str(args.source_repo), 'ls-tree', '-r', '--name-only', COMMIT, prefix], text=True).splitlines()
        for source in names:
            rel = Path('skills') / new / source[len(prefix):]
            if rel.as_posix() in {record['destination'] for record in
                    consolidation.inventory().get('external_resources', {}).get('files', [])}:
                continue
            raw = subprocess.check_output(['git', '-C', str(args.source_repo), 'show', COMMIT + ':' + source])
            dest = ROOT / 'package' / rel
            baseline = adapt(raw, dest.suffix, dest.name)
            converted = refine(baseline, rel.as_posix())
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(converted)
            files.append(source_record({'source': source, 'destination': rel.as_posix(), 'source_sha256': hashlib.sha256(raw).hexdigest(), 'adapted': converted != raw}, baseline))
    for relative, data, record in extensions('skills/fusion-design-') + resources + support:
        dest = ROOT / 'package' / relative
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        files.append(record)
    (ROOT / 'package/design-source.json').write_text(json.dumps({'repository': 'https://github.com/savvydd/jq-product-agent', 'branch': 'feat/design-handoff-contract', 'commit': COMMIT, 'adaptations': 'Isolated Skill names and parent references; remove old D/E wrapper alias. Preserve designer methods, style decisions and QA0; route Figma execution to bundled workflow, remove mandatory HTML-first and Figma-Agent bans, scope CSS-only gates to local component code. Bind design discovery, intake and routing to the product goal/scope evidence or explicit delegation; design is a stage, not a replacement product entry. MR1 localized entry overlays are hash-pinned; resource references resolve by host-selected Skill roots. Product owns reviewed interface copy, design owns presentation and page behavior. Visible copy-review handoff and formal-design artifact/source boundaries are integrated; tool checklist respects the existing Figma route and explicit carrier changes. Designer core methods, scripts, components and assets retained. The two auxiliary runtime Skills are retired; only their pinned chart dataset is retained in the unified core. The final core overlay splits the entry from the full method reference and routes by current action. Product-stage wrapper skills are not imported. Hash-pinned PR2/PR4 patches are replayed after the rc.6 baseline; three explicit local method extensions are restored. Separately curated visual resources remain in their canonical Git-versioned package paths and are hash-checked and registered on reimport. Unknown or missing inputs fail.', 'local_refinements': provenance('skills/fusion-design-'), 'files': files}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    source_path = ROOT / 'package/design-source.json'
    source = json.loads(source_path.read_text(encoding='utf-8'))
    for name in consolidation.inventory()['removed_skills']:
        stale = ROOT / 'package/skills' / name
        if stale.exists():
            shutil.rmtree(stale)
    source['core_consolidation'] = {k: v for k, v in consolidation.inventory().items() if k not in ('files', 'additions', 'external_resources')}
    source['visual_reference_library'] = inventory()['visual_reference_library']
    source['external_resources'] = consolidation.inventory().get('external_resources', {})
    source_path.write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'imported': len(files), 'adapted': sum(f['adapted'] for f in files), 'commit': COMMIT}))


if __name__ == '__main__':
    main()
