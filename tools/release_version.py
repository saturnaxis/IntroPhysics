"""Validate release metadata and published chapter entry points."""
import argparse
from pathlib import Path
import re
import yaml

ROOT = Path(__file__).resolve().parents[1]

VERSION_PATTERN = r'1\.(?:[0-9]|1[0-4])\.[0-9]{2}(?:\.[0-9]{2}){0,3}'

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--notes', action='store_true')
    parser.add_argument('--check-html', action='store_true')
    args = parser.parse_args()
    version = (ROOT / 'VERSION').read_text().strip()
    if not re.fullmatch(VERSION_PATTERN, version):
        raise SystemExit('Invalid VERSION')
    changelog = (ROOT / 'Design/CHANGELOG.md').read_text()
    match = re.search(r'^## v' + re.escape(version) + r' — [^\n]+\n(.*?)(?=^## |\Z)', changelog, re.M | re.S)
    if not match or not match.group(1).strip():
        raise SystemExit('Missing descriptive changelog entry')
    if args.check_html:
        toc = yaml.safe_load((ROOT / '_toc.yml').read_text())
        for part in toc['parts']:
            for chapter in part['chapters']:
                page = Path(chapter['file']).with_suffix('.html')
                output = ROOT / '_build/html' / page
                if not output.is_file() or not output.stat().st_size:
                    raise SystemExit(f'Missing rendered page: {page}')
    if args.notes:
        print(match.group(0).strip())
    else:
        print(version)

if __name__ == '__main__':
    main()
