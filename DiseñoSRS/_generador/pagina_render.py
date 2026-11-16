# -*- coding: utf-8 -*-
"""Arma una página HTML con el visor de diagrams.net para exportar los .drawio a PNG.
Uso: python -I pagina_render.py <carpeta_salida>; luego servir la carpeta y capturar cada '#dN svg'."""
import glob, html, json, os, sys

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', os.environ.get('TV_SUBDIR', ''), 'Diagramas')
out = sys.argv[1]
parts = []
for i, f in enumerate(sorted(glob.glob(os.path.join(base, '*.drawio')))):
    x = open(f, encoding='utf-8').read()
    cfg = json.dumps({"xml": x, "toolbar": "", "border": 16, "nav": False, "resize": True, "lightbox": False})
    name = os.path.basename(f)[:-7]
    parts.append(f'<div style="display:block;width:1750px;margin:10px;background:#fff" id="d{i}" data-name="{html.escape(name)}">'
                 f'<div class="mxgraph" data-mxgraph="{html.escape(cfg)}"></div></div>')
page = ('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600'
        '&display=swap" rel="stylesheet"><style>body{background:#fff;margin:0}</style></head><body>' + ''.join(parts) +
        '<script src="https://viewer.diagrams.net/js/viewer-static.min.js"></script></body></html>')
open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
print(len(parts))
