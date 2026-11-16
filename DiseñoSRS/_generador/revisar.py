# -*- coding: utf-8 -*-
"""Revisión rápida de un PDF: lista la primera línea de cada página y arma hojas de contacto.
Uso: python revisar.py <pdf> <carpeta_salida> <prefijo>"""
import sys, fitz
from PIL import Image

pdf, out, pref = sys.argv[1:4]
d = fitz.open(pdf)
print('Páginas:', d.page_count)
for i in range(d.page_count):
    lineas = [l for l in d[i].get_text().split('\n') if l.strip() and not l.strip().isdigit()]
    print(i + 1, ' | '.join(lineas[:2])[:90], '| ERROR' if 'Error!' in d[i].get_text() else '')
for s in range(0, d.page_count, 10):
    ims = []
    for i in range(s, min(s + 10, d.page_count)):
        p = d[i].get_pixmap(dpi=45)
        ims.append(Image.frombytes('RGB', [p.width, p.height], p.samples))
    w, h = ims[0].size
    c = Image.new('RGB', (w * 5, h * ((len(ims) + 4) // 5)), 'white')
    for k, im in enumerate(ims):
        c.paste(im, ((k % 5) * w, (k // 5) * h))
    c.save(f'{out}/{pref}{s // 10 + 1}.png')
