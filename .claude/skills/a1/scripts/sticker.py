#!/usr/bin/env python3
"""Turn a cut-out PNG (transparent background) into an A1 paper sticker: cream border + room for a drop shadow.
usage: hyperframes remove-background photo.jpg -o cut.png && python3 sticker.py cut.png assets/img/creator.png
The skill already ships the creator's sticker in ../assets/creator.png; use this only for a new photo."""
import sys
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert("RGBA")
im = im.resize((900, int(im.height * 900 / im.width)), Image.LANCZOS)
pad = 40; W, H = im.size
c = Image.new("RGBA", (W + 2 * pad, H + pad), (0, 0, 0, 0)); c.paste(im, (pad, pad), im)
a = c.split()[-1].point(lambda v: 255 if v > 100 else 0)
border = a.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(1.2))
white = Image.new("RGBA", c.size, (246, 238, 224, 255)); white.putalpha(border)
out = Image.new("RGBA", c.size, (0, 0, 0, 0)); out.alpha_composite(white); out.alpha_composite(c)
out.save(sys.argv[2], optimize=True); print(sys.argv[2], out.size)
