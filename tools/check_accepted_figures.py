"""Fail closed on drift from archival figure baselines. Never regenerate the registry in CI."""
import hashlib
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def check_accepted_figures(root=ROOT):
    registry = json.loads((root / 'Design/accepted-figure-registry.json').read_text())
    def verify(data, expected, label):
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f'Unauthorized accepted figure change: {label}')
    for item in registry['files']:
        verify((root / item['path']).read_bytes(), item['sha256'], item['path'])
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
            verify(data, cell['sha256'], label)
if __name__ == '__main__':
    check_accepted_figures()
