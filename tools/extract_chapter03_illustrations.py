"""Extract transparent sprites from the preserved generated atlas, without redrawing them."""
from pathlib import Path
from PIL import Image
OUT = Path('Chapter03/figures/illustrations')
atlas = Image.open(OUT/'sprite-atlas.png').convert('RGBA')
assert atlas.size == (1536, 1024)
names = [['cart','plane','dragster'], ['car-blue','car-red',None], ['horse-standing','horse-gathered','horse-extended']]
y_edges = [0,320,680,1024]
def trim(img):
    bounds = img.getchannel('A').point(lambda a: 255 if a>=24 else 0).getbbox()
    assert bounds
    return img.crop(bounds)
for row, row_names in enumerate(names):
    for col, name in enumerate(row_names):
        if name:
            img = atlas.crop((512*col,y_edges[row],512*(col+1),y_edges[row+1]))
            trim(img).save(OUT/f'{name}.png',optimize=True)
tower = OUT/'tower-original.png'
if tower.exists():
    trim(Image.open(tower).convert('RGBA')).save(OUT/'building.png',optimize=True)
else:
    trim(atlas.crop((1024,320,1536,680))).save(OUT/'building.png',optimize=True)
