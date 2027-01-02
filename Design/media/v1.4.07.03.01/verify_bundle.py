"""Check the retained figure bundle and optionally exact rerendered PNGs."""
from pathlib import Path
import argparse, json, hashlib
from PIL import Image
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
parser = argparse.ArgumentParser()
parser.add_argument('--rendered', type=Path)
args = parser.parse_args()
manifest = json.loads((HERE/'manifest.json').read_text())
expected = {'force-student.png':(1240,552), 'inertia-air-hockey.png':(1440,444),
            'car-equilibrium.png':(1440,396), 'external-car-forces.png':(1600,820),
            'force-mass-comparison.png':(1600,820), 'runner-third-law.png':(1440,540)}
for item in manifest['files']:
    path = REPO/item['path']
    b = path.read_bytes()
    assert len(b)==item['size'] and hashlib.sha256(b).hexdigest()==item['sha256'], path
    if path.name in expected:
        with Image.open(path) as im:
            assert im.size == expected[path.name], path
        if args.rendered:
            assert (args.rendered/path.name).read_bytes()==b, path
print(f"{len(manifest['files'])} exact manifest entries; six dimensions verified")
