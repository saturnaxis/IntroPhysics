"""Fail closed on drift from archival figure baselines. Never regenerate the registry in CI."""
import hashlib
import json
import re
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

def figure_directive(cells, label, kind="figure-md"):
    """Locate exactly one complete figure-md block by stable label, not cell index."""
    opening = re.compile(r"^[ \t]*(`{3,}|~{3,})\{figure-md\}[ \t]+" + re.escape(label) + r"[ \t]*$")
    if kind == "etamu-tab-figure":
        opening = re.compile(r"^[ \t]*(`{3,}|~{3,})\{etamu-tab-figure\}[ \t]*$")
    elif kind != "figure-md":
        raise ValueError("Unsupported protected directive kind")
    blocks = []
    for cell in cells:
        if cell.get('cell_type') != 'markdown':
            continue
        lines = ''.join(cell['source']).splitlines(keepends=True)
        for i, line in enumerate(lines):
            match = opening.fullmatch(line.rstrip('\r\n'))
            if not match:
                continue
            if kind == "etamu-tab-figure" and (i+1 >= len(lines) or lines[i+1].strip() != ":label: " + label):
                continue
            closing = re.compile(r"^[ \t]*" + re.escape(match[1]) + r"[ \t]*$")
            for j in range(i + 1, len(lines)):
                if closing.fullmatch(lines[j].rstrip('\r\n')):
                    blocks.append(''.join(lines[i:j+1]).rstrip('\r\n').encode())
                    break
            else:
                raise ValueError(f'Unclosed accepted figure directive: {label}')
    if len(blocks) != 1:
        raise ValueError(f'Expected exactly one accepted figure directive: {label}; found {len(blocks)}')
    return blocks[0]

def check_accepted_figures(root=ROOT, *, require_final=False):
    registry = json.loads((root / 'Design/accepted-figure-registry.json').read_text())
    candidates = deployment_candidates(root, registry)
    typography_path = root / 'Design/CHAPTER02_TYPOGRAPHY_CANDIDATE.json'
    if typography_path.exists() and hashlib.sha256(typography_path.read_bytes()).hexdigest() != 'c35275ea7d8c631b0daf0e2db6ca1c9bc0c534d3df5c0be1db4c001e06feeba6':
        raise ValueError('Unauthorized closed typography record change')
    if require_final and candidates:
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
            if require_final and cell.get('pending_acceptance'):
                raise ValueError(f'Corrected cell acceptance pending: {item["path"]} cell {index}')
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
            verify(data, cell['sha256'], label)
    for item in registry.get('markdown_directives', []):
        if require_final and item.get('pending_acceptance'):
            raise ValueError(f"Corrected directive acceptance pending: {item['label']}")
        cells = json.loads((root / item['path']).read_text())['cells']
        verify(figure_directive(cells, item['label'], item.get('kind', 'figure-md')), item['sha256'], item['label'])
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-final', action='store_true')
    check_accepted_figures(require_final=parser.parse_args().require_final)
