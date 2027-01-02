from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import numpy as np
base=Path(__file__).parent
im=Image.open(base/'skater-fbd.webp').convert('RGB')
a=np.array(im)
# Replace only the word, retaining the original surrounding text and artwork.
box=(1123,779,1187,802)
x0,y0,x1,y1=box
bg=im.crop((x0,799,x1,800)).resize((x1-x0,y1-y0))
im.paste(bg,(x0,y0))
font=ImageFont.truetype('/usr/share/fonts/truetype/croscore/Arimo-Regular.ttf',20)
ImageDraw.Draw(im).text((1127,796),'purple',font=font,fill=(10,10,10),anchor='ls')
b=np.array(im); mask=np.any(a!=b,axis=2); mask[y0:y1,x0:x1]=False; assert not mask.any()
im.save(base/'M01b_text_preview.png')
im.crop((1075,715,1310,865)).resize((705,450)).save(base/'M01b_text_detail.png')
