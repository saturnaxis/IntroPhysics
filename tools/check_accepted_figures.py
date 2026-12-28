"""Fail closed on drift from archival figure baselines. Never regenerate the registry in CI."""
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CANDIDATE_RECORD = 'Design/CHAPTER03_RESPONSIVE_CORRECTION.json'
CANDIDATE_RECORD_SHA256 = None
CANDIDATE_PATHS = frozenset(('_static/interactives/signed-motion.html', '_static/interactives/free-fall.html', '_static/interactives/signed-area.html', '_static/interactives/kinematics-slope.html'))

def deployment_candidates(root, registry):
    path = root / CANDIDATE_RECORD
    if not path.exists():
        return {}
    raw = path.read_bytes()
    record = json.loads(raw)
    if record['status'] != 'deployment-authorized; hosted visual acceptance pending':
        # No exception applies to any other state.
        return {}
    if hashlib.sha256(raw).hexdigest() != CANDIDATE_RECORD_SHA256:
        raise ValueError('Unauthorized candidate record change')
    entries = record['exceptions']
    accepted = {item['path']: item['sha256'] for item in registry['files']}
    if len(entries) != len(CANDIDATE_PATHS) or {e['path'] for e in entries} != CANDIDATE_PATHS:
        raise ValueError('Unauthorized candidate scope')
    for e in entries:
        if accepted.get(e['path']) != e['accepted_sha256']:
            raise ValueError('Candidate restoration baseline mismatch: ' + e['path'])
    return {e['path']: e['candidate_sha256'] for e in entries}

def check_accepted_figures(root=ROOT, *, require_final=False):
    registry = json.loads((root / 'Design/accepted-figure-registry.json').read_text())
    candidates = deployment_candidates(root, registry)
    typography = {}
    typography_path = root / 'Design/CHAPTER02_TYPOGRAPHY_CANDIDATE.json'
    if typography_path.exists():
        raw = typography_path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != '779cf21895fc748e9e4e44e7399ab087f6284e7e41863a880146585c2929baed':
            raise ValueError('Unauthorized typography candidate record')
        record = json.loads(raw)
        accepted = {c['index']: c['sha256'] for n in registry['notebooks'] if n['path'] == 'Chapter02/vectors.ipynb' for c in n['cells']}
        for entry in record['exceptions']:
            index = entry['index']
            if index not in (38, 41, 49, 53) or accepted.get(index) != entry['accepted_sha256']:
                raise ValueError('Unauthorized typography scope')
            typography[('Chapter02/vectors.ipynb', index)] = entry['candidate_sha256']
    if require_final and (candidates or typography):
        raise ValueError('Hosted visual acceptance pending; milestone prohibited')
    def verify(data, expected, label):
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f'Unauthorized accepted figure change: {label}')
    for item in registry['files']:
        verify((root / item['path']).read_bytes(), candidates.get(item['path'], item['sha256']), item['path'])
    for item in registry['notebooks']:
        cells = json.loads((root / item['path']).read_text())['cells']
        for cell in item['cells']:
            index = cell['index']
            data = json.dumps(cells[index], sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
            label = f"{item['path']} cell {index}"
            if 'restoration' in cell:
                correction = cell['restoration']
                if (item['path'], index, correction['scope']) not in {('Chapter02/vectors.ipynb', 55, 'isolate_font_size_10'), ('Chapter02/vectors.ipynb', 68, 'isolate_font_size_10')}:
                    raise ValueError(f'Unauthorized restoration scope: {label}')
                verify(data, correction['candidate_sha256'], label)
                # Reverse only the documented wrapper and prove archival identity.
                original = dict(cells[index])
                source = original['source']
                if source[3:5] != ["# Preserve the accepted figure's typography during full-notebook execution.\n", "with plt.rc_context({'font.size': 10}):\n"]:
                    raise ValueError(f'Unexpected restoration wrapper: {label}')
                original['source'] = source[:3] + [line[4:] if line.strip() else line for line in source[5:]]
                data = json.dumps(original, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
            verify(data, typography.get((item['path'], index), cell['sha256']), label)
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-final', action='store_true')
    check_accepted_figures(require_final=parser.parse_args().require_final)
