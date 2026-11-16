# -*- coding: utf-8 -*-
"""Funciones de maquetación con la identidad de Scriptify (Poppins, Libre Baskerville, morado 9900FF).
Toma como plantilla el último Documento de Visión para conservar portada, logo, encabezados y numeración."""
import copy, json, os, re
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PLANTILLA = os.path.join(RAIZ, 'NuestrosAvances', 'DocumentoDeVision', 'Documento de Visión Corrección Comando.docx')
SUBDIR = os.environ.get('TV_SUBDIR', '')  # '' = versión Ultimate; 'Gratuita' = versión con licencias gratuitas
DIAG = os.path.join(RAIZ, 'DiseñoSRS', SUBDIR, 'Diagramas')
ENLACES = json.load(open(os.path.join(DIAG, 'enlaces.json'), encoding='utf-8'))
MORADO, MORADO_T = '9900FF', 'EFDCFF'
ANCHO_TEXTO = 15.0  # cm


def _fuente(run, nombre='Poppins', tam=12, negrita=None, cursiva=None, color=None):
    run.font.name = nombre
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), nombre)
    run.font.size = Pt(tam)
    if negrita is not None:
        run.bold = negrita
    if cursiva is not None:
        run.italic = cursiva
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


class Doc:
    def __init__(self, titulo, subtitulo, fecha='Caracas, noviembre de 2026'):
        self.d = Document(PLANTILLA)
        body = self.d.element.body
        hijos = list(body.iterchildren())
        sect = hijos[-1]
        # Conserva la portada (párrafos 0 a 17) y borra el resto
        for el in hijos[18:-1]:
            body.remove(el)
        ps = self.d.paragraphs
        it = next(i for i, p_ in enumerate(ps) if 'Documento de' in p_.text)
        self._texto_parrafo(ps[it], titulo, 'Libre Baskerville', 22, True)
        sub = copy.deepcopy(ps[it]._p)
        ps[it]._p.addnext(sub)
        from docx.text.paragraph import Paragraph
        sp = Paragraph(sub, ps[it]._parent)
        self._texto_parrafo(sp, subtitulo, 'Poppins', 12, False)
        sp.paragraph_format.space_after = Pt(6)
        # Datos de la empresa (los nombres y roles se mantienen de la plantilla)
        iu = next(i for i, p_ in enumerate(self.d.paragraphs) if p_.text.startswith('Bruno'))
        ult = self.d.paragraphs[iu]
        extra = [(f'Scriptify — Consultoría en TI · Prof. Lúcia Cardoso · NRC 16354 · {fecha}', True)]
        ancla = ult._p
        for t, b in extra:
            np_ = copy.deepcopy(ult._p)
            ancla.addnext(np_); ancla = np_
            p = Paragraph(np_, ult._parent)
            self._texto_parrafo(p, t, 'Poppins', 9, b)
            p.paragraph_format.space_after = Pt(0)
        self.d.paragraphs[iu + 1].paragraph_format.space_before = Pt(8)
        self.refs_orden, self.refs = [], {}
        self.nfig, self.ntab = 0, 0
        self.indice()

    # ------------------------------------------------------------------
    def _texto_parrafo(self, p, texto, fuente, tam, negrita):
        for r in list(p.runs)[1:]:
            r._element.getparent().remove(r._element)
        if not p.runs:
            p.add_run('')
        r = p.runs[0]
        r.text = texto
        _fuente(r, fuente, tam, negrita)

    def _salto(self):
        p = self.d.add_paragraph()
        p.add_run().add_break(WD_BREAK.PAGE)

    def indice(self):
        self.titulo('TABLA DE CONTENIDOS', nivel=0, salto=True)
        p = self.d.add_paragraph()
        r = p.add_run()
        for tipo, txt in (('begin', None), (None, 'TOC \\o "1-2" \\h \\z \\u'), ('separate', None), (None, None), ('end', None)):
            if tipo:
                fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), tipo); r._element.append(fc)
            elif txt:
                it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._element.append(it)
            else:
                t = OxmlElement('w:t'); t.text = 'Actualice el índice (F9) para ver las páginas.'; r._element.append(t)

    # Títulos ----------------------------------------------------------
    def titulo(self, texto, nivel=1, salto=True):
        p = self.d.add_paragraph()
        pf = p.paragraph_format
        pf.page_break_before = salto
        pf.keep_with_next = True
        if nivel <= 1:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pf.space_after = Pt(12)
            r = p.add_run(texto.upper())
            _fuente(r, 'Libre Baskerville', 14, True)
        else:
            pf.space_before = Pt(14); pf.space_after = Pt(6)
            r = p.add_run(texto)
            _fuente(r, 'Libre Baskerville', 12, True, color='222222')
        if nivel >= 1:
            ol = OxmlElement('w:outlineLvl'); ol.set(qn('w:val'), str(nivel - 1))
            p._p.get_or_add_pPr().append(ol)
        return p

    def sub(self, texto):
        return self.titulo(texto, nivel=2, salto=False)

    def sub3(self, texto):
        p = self.d.add_paragraph()
        p.paragraph_format.space_before = Pt(10); p.paragraph_format.keep_with_next = True
        r = p.add_run(texto); _fuente(r, 'Poppins', 11, True, color='7757EE')
        return p

    # Texto ------------------------------------------------------------
    def _citas(self, texto):
        def rep(m):
            nums = []
            for k in m.group(1).split(','):
                k = k.strip()
                if k not in self.refs_orden:
                    self.refs_orden.append(k)
                nums.append(f'[{self.refs_orden.index(k) + 1}]')
            return ' '.join(nums)
        return re.sub(r'\{\{([^}]+)\}\}', rep, texto)

    def _runs(self, p, texto, tam=12, color=None, cursiva=False):
        texto = self._citas(texto)
        for parte in re.split(r'(\*\*[^*]+\*\*)', texto):
            if not parte:
                continue
            b = parte.startswith('**')
            r = p.add_run(parte[2:-2] if b else parte)
            _fuente(r, 'Poppins', tam, b, cursiva, color)

    def p(self, texto, sangria=True, tam=12, alin='both', antes=6):
        p = self.d.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(antes); pf.space_after = Pt(2); pf.line_spacing = 1.08
        if sangria:
            pf.first_line_indent = Cm(1.25)
        p.alignment = {'both': WD_ALIGN_PARAGRAPH.JUSTIFY, 'center': WD_ALIGN_PARAGRAPH.CENTER,
                       'left': WD_ALIGN_PARAGRAPH.LEFT}[alin]
        self._runs(p, texto, tam)
        return p

    def lista(self, items, numerada=False, tam=12, sangria=0.6):
        for k, t in enumerate(items, 1):
            p = self.d.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Cm(sangria + 0.6); pf.first_line_indent = Cm(-0.6)
            pf.space_before = Pt(3); pf.space_after = Pt(3); pf.line_spacing = 1.1
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            marca = f'{k}.\t' if numerada else '•\t'
            r = p.add_run(marca); _fuente(r, 'Poppins', tam, numerada, color='7757EE')
            pf.tab_stops.add_tab_stop(Cm(sangria + 0.6))
            self._runs(p, t, tam)

    def leyenda(self, texto, enlace=None):
        p = self.d.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(10)
        self._runs(p, texto, 9, '555555')
        if enlace:
            r = p.add_run('  ·  '); _fuente(r, 'Poppins', 9, color='555555')
            self.hipervinculo(p, 'Abrir en draw.io', enlace, 9)
        return p

    def hipervinculo(self, p, texto, url, tam=10):
        rid = p.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',
                               is_external=True)
        h = OxmlElement('w:hyperlink'); h.set(qn('r:id'), rid)
        r = OxmlElement('w:r'); rpr = OxmlElement('w:rPr')
        rf = OxmlElement('w:rFonts')
        for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
            rf.set(qn(a), 'Poppins')
        c = OxmlElement('w:color'); c.set(qn('w:val'), '0563C1')
        u = OxmlElement('w:u'); u.set(qn('w:val'), 'single')
        sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(tam * 2))
        for e in (rf, c, u, sz):
            rpr.append(e)
        r.append(rpr)
        t = OxmlElement('w:t'); t.text = texto; t.set(qn('xml:space'), 'preserve'); r.append(t)
        h.append(r); p._p.append(h)

    # Figuras y tablas -------------------------------------------------
    def figura(self, archivo, titulo, ancho=ANCHO_TEXTO, prefijo=None):
        self.nfig += 1
        p = self.d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True; p.paragraph_format.space_before = Pt(6)
        p.add_run().add_picture(os.path.join(DIAG, 'png', archivo + '.png'), width=Cm(ancho))
        num = prefijo or str(self.nfig)
        self.leyenda(f'**Figura {num}.** {titulo}', ENLACES.get(archivo))

    def tabla(self, cab, filas, anchos, titulo=None, tam=9, prefijo=None, zebra=True, centrar=()):
        if titulo:
            self.ntab += 1
            pt = self.d.add_paragraph(); pt.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pt.paragraph_format.keep_with_next = True; pt.paragraph_format.space_before = Pt(8)
            self._runs(pt, f'**Tabla {prefijo or self.ntab}.** {titulo}', 9, '555555')
        t = self.d.add_table(rows=1, cols=len(cab))
        t.alignment = 1
        tbl = t._tbl
        tblPr = tbl.tblPr
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
        bord = OxmlElement('w:tblBorders')
        for lado in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            b = OxmlElement(f'w:{lado}'); b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4'); b.set(qn('w:color'), '7757EE')
            bord.append(b)
        tblPr.append(bord)

        def celda(c, texto, fondo=None, blanco=False, negrita=False, al='left'):
            tcPr = c._tc.get_or_add_tcPr()
            if fondo:
                shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), fondo)
                tcPr.append(shd)
            va = OxmlElement('w:vAlign'); va.set(qn('w:val'), 'center'); tcPr.append(va)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
            p.alignment = {'left': WD_ALIGN_PARAGRAPH.LEFT, 'center': WD_ALIGN_PARAGRAPH.CENTER}[al]
            lineas = str(texto).split('\n')
            for k, ln in enumerate(lineas):
                if k:
                    p = c.add_paragraph(); p.paragraph_format.space_after = Pt(1)
                    p.alignment = {'left': WD_ALIGN_PARAGRAPH.LEFT, 'center': WD_ALIGN_PARAGRAPH.CENTER}[al]
                if blanco:
                    r = p.add_run(ln); _fuente(r, 'Poppins', tam, True, color='FFFFFF')
                else:
                    if negrita:
                        ln = f'**{ln}**' if ln and not ln.startswith('**') else ln
                    self._runs(p, ln, tam)

        hdr = t.rows[0]
        trPr = hdr._tr.get_or_add_trPr()
        th = OxmlElement('w:tblHeader'); trPr.append(th)
        for k, c in enumerate(hdr.cells):
            celda(c, cab[k], MORADO, True, al='center')
        for i, fila in enumerate(filas):
            cells = t.add_row().cells
            cs = OxmlElement('w:cantSplit'); t.rows[-1]._tr.get_or_add_trPr().append(cs)
            for k, c in enumerate(cells):
                fondo = MORADO_T if (zebra and i % 2 == 1) else None
                celda(c, fila[k], fondo, al='center' if k in centrar else 'left')
        for row in t.rows:
            for k, c in enumerate(row.cells):
                c.width = Cm(anchos[k])
        grid = tbl.tblGrid
        for k, gc in enumerate(grid.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(anchos[k] * 567)))
        sp = self.d.add_paragraph()
        sp.paragraph_format.space_after = Pt(0); sp.paragraph_format.space_before = Pt(0)
        sp.paragraph_format.line_spacing = Pt(6)
        _fuente(sp.add_run(''), 'Poppins', 4)
        return t

    def resaltar_pendiente(self, texto):
        p = self.d.add_paragraph()
        r = p.add_run(texto); _fuente(r, 'Poppins', 10, True, color='C00000')
        r.font.highlight_color = 7  # amarillo
        return p

    # Referencias APA --------------------------------------------------
    def marcador(self):
        """Párrafo vacío donde se insertarán luego las referencias (para numerar también las citas de los apéndices)."""
        return self.d.add_paragraph()

    def referencias(self, catalogo, titulo='REFERENCIAS', ancla=None):
        body = self.d.element.body
        inicio = len(list(body.iterchildren()))
        self._referencias(catalogo, titulo)
        if ancla is not None:
            nuevos = list(body.iterchildren())[inicio - 1:-1]  # excluye sectPr final
            for el in nuevos:
                ancla._p.addprevious(el)
            body.remove(ancla._p)

    def _referencias(self, catalogo, titulo):
        self.titulo(titulo)
        faltan = [k for k in self.refs_orden if k not in catalogo]
        if faltan:
            raise KeyError(f'Referencias sin catálogo: {faltan}')
        for n, k in enumerate(self.refs_orden, 1):
            texto, url = catalogo[k]
            p = self.d.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Cm(1.0); pf.first_line_indent = Cm(-1.0); pf.space_after = Pt(6); pf.line_spacing = 1.1
            r = p.add_run(f'[{n}] '); _fuente(r, 'Poppins', 10, True)
            for parte in re.split(r'(\*[^*]+\*)', texto):
                if parte:
                    cur = parte.startswith('*')
                    r = p.add_run(parte[1:-1] if cur else parte); _fuente(r, 'Poppins', 10, False, cur)
            if url:
                r = p.add_run(' '); _fuente(r, 'Poppins', 10)
                self.hipervinculo(p, url, url, 10)

    def guardar(self, ruta):
        self.d.save(ruta)
        return ruta
