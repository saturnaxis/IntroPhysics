"""Verify Chapter 3 activity dependencies in source or actual published tree."""
import argparse, re
from pathlib import Path

def check(root):
    folder = root / '_static/interactives'
    for slug in ('signed-motion', 'free-fall', 'signed-area', 'kinematics-slope'):
        html = folder / (slug + '.html')
        for ref in re.findall(r'(?:src|href)="([^"#]+)"', html.read_text()):
            if ref.startswith(('https:', 'http:', 'data:')):
                continue
            target = (folder / ref.split('?')[0]).resolve()
            assert target.is_relative_to(root.resolve()), ref
            assert target.is_file() and target.stat().st_size, str(target)
    for name in ('cart', 'building'):
        assert (folder / 'artwork' / (name + '.png')).read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
    assert (root / '_static/etamu-explore.js').is_file()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('root', type=Path)
    check(parser.parse_args().root)
    print('Chapter 3 activity dependencies passed')
