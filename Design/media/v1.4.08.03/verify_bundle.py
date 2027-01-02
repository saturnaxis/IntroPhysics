"""Check retained inputs, renderer, exact publication PNGs and optional rerenders."""
from pathlib import Path
import argparse, json, hashlib
from PIL import Image
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
parser = argparse.ArgumentParser()
parser.add_argument('--rendered', type=Path)
args = parser.parse_args()
manifest = json.loads((HERE/'manifest.json').read_text())
expected = {'incline-weight-components.png': (1440,555),
            'tension-supported-mass.png': (1500,500),
            'tightrope-sag.png': (1440,540),
            'spring-restoring-force.png': (1500,408),
            'sled-force-components.png': (1600,550)}
found = set()
for item in manifest['files']:
    path = REPO/item['path']
    b = path.read_bytes()
    assert len(b) == item['size'] and hashlib.sha256(b).hexdigest() == item['sha256'], path
    if path.name in expected:
        with Image.open(path) as im:
            assert im.size == expected[path.name], path
        if args.rendered:
            assert (args.rendered/path.name).read_bytes() == b, path
        found.add(path.name)
assert found == set(expected)
print(f"{len(manifest['files'])} exact manifest entries; five publication dimensions verified")
