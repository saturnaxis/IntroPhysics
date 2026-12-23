"""Verify completeness of audit-only reading validation, not semantic acceptance."""
import json
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
KEYS = {'conceptual', 'examples', 'checkpoints', 'assignments', 'reference', 'multimedia', 'example_count'}


EXAMPLE_BASELINE = (4, 13, 14, 13, 16, 18, 11, 11, 17, 19, 10, 10, 15, 9)

def validate(root):
    toc = yaml.safe_load((root / '_toc.yml').read_text())
    paths = [c['file'] for p in toc['parts'] for c in p['chapters']]
    expected = {p for p in paths if re.match(r'Chapter\d{2}/', p)}
    if len(expected) != 14 or {p.split('/')[0] for p in expected} != {f'Chapter{i:02}' for i in range(1, 15)}:
        raise ValueError('Expected exactly fourteen numbered chapters')
    report = json.loads((root / '_build/reading-parsed-audit.json').read_text())
    if report.get('publication_enabled') is not False or set(report['chapters']) != expected:
        raise ValueError('Publication must be disabled and audit scope exact')
    for path, entry in report['chapters'].items():
        if 'error' in entry or set(entry.get('comparison', {})) != KEYS:
            raise ValueError(f'Incomplete parsed audit: {path}')
        for key, values in entry['comparison'].items():
            s, p, d = (values[k] for k in ('source', 'parsed', 'delta'))
            if any(type(n) is not int for n in (s, p, d)) or min(s, p) < 0 or d != p-s:
                raise ValueError(f'Invalid comparison: {path}: {key}')
        expected_count = EXAMPLE_BASELINE[int(path[7:9])-1]
        if any(entry['comparison']['example_count'][k] != expected_count for k in ('source', 'parsed')):
            raise ValueError(f'Worked-example baseline mismatch: {path}: expected {expected_count}')
        evidence = entry.get('parsed_evidence')
        if not isinstance(evidence, list) or not evidence:
            raise ValueError(f'Missing semantic evidence: {path}')
        for key in KEYS - {'example_count'}:
            total = sum(row['words'] for row in evidence if row['category'] == key and row['reason'] == 'prose')
            if total != entry['comparison'][key]['parsed']:
                raise ValueError(f'Semantic evidence count mismatch: {path}: {key}')
    for path in paths + [toc['root']]:
        html = (root / '_build/html' / Path(path).with_suffix('.html')).read_text()
        if re.search(r'class=[\"\'][^\"\']*\betamu-reading-metadata\b', html):
            raise ValueError(f'Unexpected published metadata: {path}')
        if path in expected and not re.search(r'\bwords\s*\|\s*\d+\s*min read', html):
            raise ValueError(f'Native metadata missing: {path}')
    print('14 complete parsed comparisons; Preamble excluded; native metadata retained. Semantic review still required.')


if __name__ == '__main__':
    validate(ROOT)
