#!/usr/bin/env python3
"""Exercise installation safety and delivery-reference failure handling offline."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run():
    install = load('fusion_install', ROOT / 'scripts/install.py')
    checker = load('delivery_check', ROOT / 'skills/fusion-product-agent/scripts/check_delivery.py')
    checks = []
    product_entry = (ROOT / 'skills/fusion-product-agent/SKILL.md').read_text(encoding='utf-8')
    figma_entry = (ROOT / 'skills/fusion-figma-workflow/SKILL.md').read_text(encoding='utf-8')
    figma_execution = (ROOT / 'skills/fusion-figma-workflow/references/figma-execution.md').read_text(encoding='utf-8')
    task_package = (ROOT / 'skills/fusion-figma-workflow/references/task-package.md').read_text(encoding='utf-8')
    initialization = (ROOT / 'skills/fusion-figma-workflow/references/initialization.md').read_text(encoding='utf-8')
    routing = (ROOT / 'skills/fusion-product-agent/references/design-and-demo.md').read_text(encoding='utf-8')
    formal_delivery = (ROOT / 'skills/fusion-product-agent/references/formal-design-delivery.md').read_text(encoding='utf-8')
    product_start = (ROOT / 'skills/fusion-product-agent/references/product-start.md').read_text(encoding='utf-8')
    feedback = (ROOT / 'skills/fusion-product-agent/references/feedback-reporting.md').read_text(encoding='utf-8')
    tiexin_source = json.loads((ROOT / 'tiexin-doc-source.json').read_text(encoding='utf-8'))
    assert '用户明确指定Figma Agent的范围在接单时传入逐页任务包' in product_entry
    assert '标为 Figma Agent 的页面不得自行改走 HTML' in figma_entry
    assert '不继续该页 Demo 还原' in figma_execution
    assert 'Figma Agent 执行证据' in task_package
    assert '通过 Question 一次提出两种选择' in initialization
    assert '选择 HTML 后记录本轮本地路线' in initialization
    assert '没有可用账号不等于已有 Figma 稿失效' in initialization
    assert '账号与执行条件' in task_package
    assert '不能仅凭“HTML”“Demo”或“Figma”' in routing
    assert '接单时传入逐页任务包' in routing
    assert '用户指定制作方式' in task_package
    assert '有账号但本轮缺少 Agent 权益' in initialization
    assert '只有本轮明确同时要求正式 Demo' in formal_delivery
    assert '仅交 HTML 设计稿或代码 Demo' in (ROOT / 'skills/fusion-figma-workflow/references/preflight.md').read_text(encoding='utf-8')
    assert '目标用户、用户目标、使用场景' in product_start
    assert '方案决策和实际执行是两层授权' in product_start
    assert '不再展示草稿请二次确认' in feedback
    assert 'tiexin-doc' in feedback
    assert '9aba7c737f29480da134a945bf7783a4' in feedback
    assert tiexin_source['source_version'] == '2026.08.25+b6cf578'
    assert tiexin_source['artifact_sha256'] == '0cd34dd09582a176f87e349eba94bfb7fb5f74cebf4a9a7bde87c8351635ed96'
    checks.append('selected Figma Agent route cannot be replaced by HTML and requires editable-node evidence before Demo reconstruction')
    checks.append('request intent, explicit tool choice, unavailable Figma capabilities, and HTML design scope remain distinct')
    with tempfile.TemporaryDirectory(prefix='fusion-package-test-') as tmp:
        base = Path(tmp)
        for mode in ['skill', 'agent']:
            project = base / mode
            install.install(project, mode, dry_run=True)
            assert not project.exists(), 'dry run wrote project'
            checks.append(mode + ': dry run makes no files')
            result = install.install(project, mode)
            target = Path(result['skill_or_resource'])
            assert install.digest_tree(target) == install.digest_tree(ROOT / 'skills/fusion-product-agent')
            assert len(result['resources']) == 4
            for name, dest in result['resources'].items():
                assert install.digest_tree(Path(dest)) == install.digest_tree(ROOT / 'skills' / name)
            assert (target.parent / 'fusion-design-core/component-recipes/registry.json').is_file()
            assert (target.parent / 'fusion-design-core/scripts/chart_reference.py').is_file()
            assert (target.parent / 'fusion-design-core/data/charts.csv').is_file()
            assert not (target.parent / 'fusion-design-ui-ux-pro-max').exists()
            assert not (target.parent / 'fusion-design-impeccable').exists()
            figma = target.parent / 'fusion-figma-workflow'
            assert len(list(figma.rglob('*.md'))) == 7
            assert (figma / 'references/design-to-demo.md').is_file()
            assert (figma / 'references/initialization.md').is_file()
            tiexin = target.parent / 'tiexin-doc'
            assert (tiexin / 'SKILL.md').is_file()
            assert (tiexin / 'references/tencent-office-mcp.md').is_file()
            assert (tiexin / 'scripts/tiexin_cli_helper.py').is_file()
            checks.append(mode + ': design, Figma and tiexin-doc feedback dependencies installed with sibling paths intact')
            assert not (project / ('.codex/resources/fusion-product-agent' if mode == 'skill' else '.agents/skills/fusion-product-agent')).exists()
            checks.append(mode + ': copied complete independent rule tree; only selected registration mode')
            before = install.digest_tree(project)
            try:
                install.install(project, mode)
                raise AssertionError('existing install overwritten')
            except ValueError:
                pass
            assert before == install.digest_tree(project)
            checks.append(mode + ': repeat install refused without changing files')
        project = base / 'existing-config'
        (project / '.codex').mkdir(parents=True)
        config = project / '.codex/config.toml'
        original = '# project preferences\nmodel = "existing-model"\n'
        config.write_text(original)
        install.install(project, 'agent')
        assert config.read_text() == original
        checks.append('existing project config preserved byte-for-byte')
        outside = base / 'outside'
        outside.mkdir()
        project = base / 'symlink'
        project.mkdir()
        (project / '.agents').symlink_to(outside, target_is_directory=True)
        try:
            install.install(project, 'skill')
            raise AssertionError('symlink escape accepted')
        except ValueError:
            pass
        assert not list(outside.iterdir())
        checks.append('symlink destination escape refused')
        for mode in ['skill', 'agent']:
            project = base / ('dependency-collision-' + mode)
            dependency = project / ('.agents/skills' if mode == 'skill' else '.codex/resources') / 'fusion-design-core'
            dependency.mkdir(parents=True)
            (dependency / 'custom.txt').write_text('keep local work')
            before = install.digest_tree(project)
            try:
                install.install(project, mode)
                raise AssertionError('existing design dependency overwritten')
            except ValueError:
                pass
            assert before == install.digest_tree(project)
            checks.append(mode + ': dependency collision refuses entire install without partial writes')
        project = base / 'rollback'
        real_rename = install.os.rename
        moves = []
        def fail_second_move(src, dst):
            moves.append(dst)
            if len(moves) == 2:
                raise OSError('simulated failure during dependency installation')
            return real_rename(src, dst)
        with patch.object(install.os, 'rename', side_effect=fail_second_move):
            try:
                install.install(project, 'agent')
                raise AssertionError('simulated failure not raised')
            except OSError:
                pass
        assert not install.digest_tree(project), 'failed install left files behind'
        checks.append('failure during multi-Skill installation rolls back copied resources')
        for mode in ['skill', 'agent']:
            project = base / ('figma-collision-' + mode)
            dependency = project / ('.agents/skills' if mode == 'skill' else '.codex/resources') / 'fusion-figma-workflow'
            dependency.mkdir(parents=True)
            (dependency / 'custom.txt').write_text('keep local Figma workflow')
            before = install.digest_tree(project)
            try:
                install.install(project, mode)
                raise AssertionError('existing Figma workflow overwritten')
            except ValueError:
                pass
            assert before == install.digest_tree(project)
            checks.append(mode + ': Figma dependency collision refuses install without partial writes')
        for mode in ['skill', 'agent']:
            project = base / ('tiexin-collision-' + mode)
            dependency = project / ('.agents/skills' if mode == 'skill' else '.codex/resources') / 'tiexin-doc'
            dependency.mkdir(parents=True)
            (dependency / 'custom.txt').write_text('keep local tiexin-doc')
            before = install.digest_tree(project)
            try:
                install.install(project, mode)
                raise AssertionError('existing tiexin-doc overwritten')
            except ValueError:
                pass
            assert before == install.digest_tree(project)
            checks.append(mode + ': tiexin-doc dependency collision refuses install without partial writes')
        fixture = base / 'delivery'
        fixture.mkdir()
        (fixture / 'rules.md').write_text('Rule R1 version 2\n')
        (fixture / 'decision.md').write_text('User source reference, scope R1 v2\n')
        (fixture / 'demo.html').write_text('<button>Submit</button>')
        data = {'schema_version': 1, 'rules': [{'id': 'R1', 'version': '2', 'status': 'confirmed', 'source': 'rules.md', 'source_sha256': hashlib.sha256((fixture / 'rules.md').read_bytes()).hexdigest(), 'decision_evidence': 'decision.md'}],
                'artifacts': [{'id': 'demo', 'required': True, 'status': 'done', 'path': 'demo.html', 'covers': {'R1': '2'}}]}
        assert checker.check(data, fixture)['reference_check_passed']
        checks.append('valid declared local references pass with explicit semantic limitation')
        variants = []
        d = copy.deepcopy(data); d['artifacts'][0]['covers']['R1'] = '1'; variants.append(('stale rule coverage', d))
        d = copy.deepcopy(data); d['artifacts'][0]['path'] = 'missing.html'; variants.append(('missing delivered file', d))
        d = copy.deepcopy(data); d['artifacts'][0]['path'] = '../outside'; variants.append(('delivery path escape', d))
        d = copy.deepcopy(data); d['rules'][0]['status'] = 'proposed'; variants.append(('required delivery using undecided rule', d))
        d = copy.deepcopy(data); d['artifacts'][0]['status'] = 'not_applicable'; d['artifacts'][0]['reason'] = 'skip'; variants.append(('required artifact silently marked not applicable', d))
        d = copy.deepcopy(data); d['rules'][0]['decision_evidence'] = 'missing.md'; variants.append(('missing declared decision evidence', d))
        d = copy.deepcopy(data); d['artifacts'].append(d['artifacts'][0]); variants.append(('duplicate artifact id', d))
        for label, variant in variants:
            assert not checker.check(variant, fixture)['reference_check_passed'], label
            checks.append('rejects ' + label)
        (fixture / 'rules.md').write_text('Changed rule, same declared version\n')
        assert not checker.check(data, fixture)['reference_check_passed']
        checks.append('source hash detects changed content despite unchanged declared version')
        gate_root = base / 'delivery-gates'
        gate_root.mkdir()
        (gate_root / 'rules.md').write_text('Rule R1 version 1\n')
        (gate_root / 'decision.md').write_text('Approved proposal v1\n')
        (gate_root / 'proposal.md').write_text('# Proposal\nR1\n')
        (gate_root / 'copy.md').write_text('| COPY-01 | Submit |\n')
        (gate_root / 'prd.md').write_text('# PRD\nUses COPY-01\n')
        (gate_root / 'demo.html').write_text('<button>COPY-01 Submit</button>\n')
        gate_data = {
            'schema_version': 1,
            'rules': [{'id': 'R1', 'version': '1', 'status': 'confirmed', 'source': 'rules.md',
                       'source_sha256': hashlib.sha256((gate_root / 'rules.md').read_bytes()).hexdigest(),
                       'decision_evidence': 'decision.md'}],
            'artifacts': [
                {'id': 'proposal', 'kind': 'proposal', 'required': True, 'status': 'done', 'confirmed': True,
                 'path': 'proposal.md', 'covers': {'R1': '1'}},
                {'id': 'copy', 'kind': 'copy_baseline', 'required': True, 'status': 'done', 'require_all_used': True,
                 'path': 'copy.md', 'covers': {'R1': '1'}},
                {'id': 'prd', 'kind': 'prd', 'required': True, 'status': 'done', 'proposal_confirmed': True,
                 'proposal_decision_evidence': 'decision.md', 'path': 'prd.md', 'covers': {'R1': '1'}},
                {'id': 'demo', 'kind': 'demo', 'required': True, 'status': 'done',
                 'path': 'demo.html', 'covers': {'R1': '1'}},
            ],
        }
        assert checker.check(gate_data, gate_root)['reference_check_passed']
        checks.append('valid two-stage PRD, COPY baseline coverage and clean Demo pass')
        g = copy.deepcopy(gate_data); g['artifacts'][0]['confirmed'] = False
        assert not checker.check(g, gate_root)['reference_check_passed']
        checks.append('rejects done PRD when proposal is unconfirmed')
        g = copy.deepcopy(gate_data); g['artifacts'][2].pop('proposal_confirmed'); g['artifacts'][2].pop('proposal_decision_evidence')
        assert not checker.check(g, gate_root)['reference_check_passed']
        checks.append('rejects done PRD without proposal confirmation or evidence')
        g = copy.deepcopy(gate_data); g['artifacts'][2]['proposal_decision_evidence'] = 'missing-decision.md'
        assert not checker.check(g, gate_root)['reference_check_passed']
        checks.append('rejects PRD with missing proposal decision evidence')
        (gate_root / 'prd.md').write_text('# PRD\nUses COPY-01 and COPY-99\n')
        assert not checker.check(gate_data, gate_root)['reference_check_passed']
        checks.append('rejects orphan COPY id referenced outside copy_baseline')
        (gate_root / 'prd.md').write_text('# PRD\nUses COPY-01\n')
        g = copy.deepcopy(gate_data); g['artifacts'][2]['copy_ids'] = ['COPY-01', 'COPY-88']
        assert not checker.check(g, gate_root)['reference_check_passed']
        checks.append('rejects unknown declared copy_ids entry')
        (gate_root / 'copy.md').write_text('| COPY-01 | Submit |\n| COPY-02 | Unused |\n')
        assert not checker.check(gate_data, gate_root)['reference_check_passed']
        checks.append('rejects unused COPY id when require_all_used is true')
        (gate_root / 'copy.md').write_text('| COPY-01 | Submit |\n')
        (gate_root / 'demo.html').write_text('<div>本Demo展示：仅供演示 COPY-01</div>\n')
        assert not checker.check(gate_data, gate_root)['reference_check_passed']
        checks.append('rejects formal Demo containing banned meta or placeholder copy')
    return {'test_check_passed': True, 'checks': checks, 'count': len(checks),
            'limits': 'Offline script behavior only. Fixtures are synthetic and do not prove semantic product quality.'}


if __name__ == '__main__':
    print(json.dumps(run(), ensure_ascii=False, indent=2))
