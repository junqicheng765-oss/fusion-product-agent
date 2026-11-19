"""Replay the final, hash-pinned design-core consolidation after prior adapters."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent / 'overlays/design-core-consolidation'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inventory():
    return json.loads((ROOT / 'metadata.json').read_text(encoding='utf-8'))


def is_current(data, relative):
    record = inventory()['files'].get(relative)
    return bool(record and digest(data) == record['sha256'])


def consolidate(data, relative):
    record = inventory()['files'].get(relative)
    if record is None or digest(data) == record['sha256']:
        return data
    if digest(data) != record['baseline_sha256']:
        raise ValueError('Unknown consolidation input: ' + relative)
    patch = ROOT / record['patch']
    if digest(patch.read_bytes()) != record['patch_sha256']:
        raise ValueError('Consolidation patch digest differs: ' + relative)
    with tempfile.TemporaryDirectory(prefix='fusion-core-') as temporary:
        target = Path(temporary) / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        subprocess.run(['git', 'apply', '--whitespace=error', str(patch)], cwd=temporary,
                       check=True, capture_output=True)
        result = target.read_bytes()
    if digest(result) != record['sha256']:
        raise ValueError('Consolidation output differs: ' + relative)
    return result


def additions():
    result = []
    for relative, record in inventory()['additions'].items():
        data = (ROOT / record['file']).read_bytes()
        if digest(data) != record['sha256']:
            raise ValueError('Consolidation addition digest differs: ' + relative)
        source = {k: v for k, v in record.items() if k != 'file'}
        source.update(destination=relative, adapted=False)
        result.append((relative, data, source))
    return result
