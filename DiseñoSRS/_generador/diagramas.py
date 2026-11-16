# -*- coding: utf-8 -*-
"""Genera los diagramas draw.io de Toga Virtual (DV corregido y SRS) y sus enlaces.

Uso:  python -I diagramas.py   -> escribe ../Diagramas/*.drawio y ../Diagramas/Enlaces draw.io.md
"""
import base64, os, urllib.parse, zlib
from datetime import date
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Diagramas')
MORADO, LIMA, MORADO_T, GRIS = '#7757EE', '#E3ED58', '#EFDCFF', '#555555'
FONT = 'fontFamily=Poppins;'

# Marcas de automatización
TAG = {
    'A': ('fillColor=#EFDCFF;strokeColor=#7757EE;', '[A]'),
    'S': ('fillColor=#F6F9C8;strokeColor=#9AA61B;', '[S]'),
    'M': ('fillColor=#FFFFFF;strokeColor=#555555;', '[M]'),
}


class D:
    def __init__(self, did, name, w=1400, h=900):
        self.did, self.name, self.w, self.h = did, name, w, h
        self.cells, self.n = [], 0

    def _id(self):
        self.n += 1
        return f'{self.did}-{self.n}'

    def v(self, text, x, y, w, h, style, parent='1'):
        i = self._id()
        self.cells.append(
            f'<mxCell id="{i}" value="{escape(text, {chr(34): "&quot;"})}" style="{style}" vertex="1" parent="{parent}">'
            f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def e(self, a, b, label='', style='', pts=None, lx=None):
        i = self._id()
        geo = '<mxGeometry relative="1" as="geometry"' + (f' x="{lx}"' if lx is not None else '') + '>'
        if pts:
            geo += '<Array as="points">' + ''.join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts) + '</Array>'
        geo += '</mxGeometry>'
        st = ('edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;strokeColor=#444444;'
              'fontSize=11;fontColor=#222222;labelBackgroundColor=#FFFFFF;' + FONT + style)
        self.cells.append(
            f'<mxCell id="{i}" value="{escape(label, {chr(34): "&quot;"})}" style="{st}" edge="1" parent="1" '
            f'source="{a}" target="{b}">{geo}</mxCell>')
        return i

    # Formas de uso frecuente -------------------------------------------
    def titulo(self, text, y=10, size=18):
        return self.v(text, 20, y, self.w - 40, 34,
                      f'text;html=1;align=center;verticalAlign=middle;fontSize={size};fontStyle=1;fontColor=#222222;{FONT}')

    def nota(self, text, x, y, w, h, size=11, align='left'):
        return self.v(text, x, y, w, h,
                      f'text;html=1;whiteSpace=wrap;align={align};verticalAlign=top;fontSize={size};fontColor=#333333;{FONT}')

    def accion(self, text, x, y, w=210, h=62, tag='M'):
        st, mark = TAG[tag]
        return self.v(f'{mark} {text}', x, y, w, h,
                      f'rounded=1;arcSize=30;whiteSpace=wrap;html=1;fontSize=11;strokeWidth=1.5;{st}{FONT}')

    def inicio(self, x, y):
        return self.v('', x, y, 26, 26, 'ellipse;html=1;fillColor=#222222;strokeColor=#222222;')

    def fin(self, x, y):
        return self.v('', x, y, 28, 28, 'ellipse;shape=doubleEllipse;html=1;fillColor=#222222;strokeColor=#222222;')

    def decision(self, text, x, y, w=150, h=80):
        return self.v(text, x, y, w, h,
                      f'rhombus;whiteSpace=wrap;html=1;fontSize=10;fillColor=#FFFFFF;strokeColor=#7757EE;strokeWidth=1.5;{FONT}')

    def carril(self, text, x, y, w, h):
        return self.v(text, x, y, w, h,
                      'swimlane;html=1;startSize=34;horizontal=1;fillColor=#7757EE;fontColor=#FFFFFF;fontSize=12;'
                      f'swimlaneFillColor=#FBFAFF;strokeColor=#7757EE;fontStyle=1;whiteSpace=wrap;{FONT}')

    def leyenda(self, x, y):
        self.nota('<b>Leyenda</b>', x, y, 200, 20)
        for k, (t, d) in enumerate([('A', 'Automatizada por el SI'), ('S', 'Semiautomatizada (el SI prepara, la persona confirma)'),
                                    ('M', 'Manual (la realiza la persona)')]):
            st, mark = TAG[t]
            self.v(mark, x, y + 24 + k * 30, 44, 24, f'rounded=1;html=1;fontSize=10;{st}{FONT}')
            self.nota(d, x + 52, y + 26 + k * 30, 330, 24, 10)

    def xml(self):
        body = ''.join(self.cells)
        return (f'<mxfile host="drawio"><diagram id="{self.did}" name="{escape(self.name)}">'
                f'<mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" page="1" pageScale="1" '
                f'pageWidth="{self.w}" pageHeight="{self.h}" math="0" shadow="0" background="#FFFFFF"><root>'
                f'<mxCell id="0"/><mxCell id="1" parent="0"/>{body}</root></mxGraphModel></diagram></mxfile>')


RAW = 'https://raw.githubusercontent.com/fabsilvax/IngenieriaDeRequisitos/main/Dise%C3%B1oSRS/Diagramas/'
LIMITE_WORD = 2000  # Word no admite hipervínculos de más de ~2 080 caracteres


def enlace(xml):
    """Enlace autocontenido (#R): XML con codificación mínima, deflate y base64 sin escapar."""
    raw = urllib.parse.quote(xml, safe=" <>=\"/;:#,.()!*'-_~?&@[]{}+$|")
    comp = zlib.compressobj(9, zlib.DEFLATED, -15)
    data = comp.compress(raw.encode()) + comp.flush()
    return 'https://app.diagrams.net/#R' + base64.b64encode(data).decode()


def enlace_repo(nombre):
    """Enlace corto (#U) que abre el .drawio publicado en el repositorio de GitHub."""
    return 'https://app.diagrams.net/#U' + urllib.parse.quote(RAW + urllib.parse.quote(nombre) + '.drawio', safe='')


# ---------------------------------------------------------------------------
def flujo_valor():
    d = D('fv', 'Flujo de valor Toga Virtual', 1500, 560)
    d.titulo('Flujo de valor de Toga Virtual: del simulacro a la evidencia verificable en LinkedIn')
    # Bandas de aplicación
    bandas = [('TalentLMS (generalista)', 30, 230, '#F6F9C8', '#9AA61B'),
              ('SimLab VR Studio Ultimate (especializada, IA)', 270, 700, '#EFDCFF', MORADO),
              ('TalentLMS (generalista)', 980, 230, '#F6F9C8', '#9AA61B'),
              ('LinkedIn (entorno)', 1220, 250, '#FFFFFF', GRIS)]
    for t, x, w, f, s in bandas:
        d.v(t, x, 60, w, 330, f'rounded=1;arcSize=6;html=1;verticalAlign=top;fontStyle=1;fontSize=12;fillColor={f};'
                               f'strokeColor={s};dashed=1;{FONT}')
    pasos = [
        ('Inscribirse y elegir caso y rol', 50, 'S'),
        ('Ensayar la audiencia en sala multiusuario (RV, PC o móvil)', 290, 'M'),
        ('Juez, testigos y contraparte con IA conducen y revisan cada intervención', 520, 'A'),
        ('Rúbrica calificada y coevaluación; resultado enviado por xAPI', 750, 'A'),
        ('Certificado automático si el puntaje es ≥ 70 y reporte de progreso', 1000, 'A'),
        ('«Agregar al perfil»: formulario precargado; el estudiante confirma', 1240, 'S'),
    ]
    ids = []
    for t, x, tag in pasos:
        ids.append(d.accion(t, x, 140, 190, 110, tag))
    for a, b in zip(ids, ids[1:]):
        d.e(a, b)
    org = d.v('Firmas, departamentos jurídicos y tribunales consultan la evidencia; el estudiante se postula a pasantías',
              1240, 290, 190, 90, f'rounded=1;whiteSpace=wrap;html=1;fontSize=11;fillColor=#FFFFFF;strokeColor={GRIS};dashed=1;{FONT}')
    d.e(ids[-1], org)
    rec = d.accion('Recomendación del siguiente caso según el criterio más débil', 1000, 290, 190, 80, 'A')
    d.e(ids[4], rec)
    d.e(rec, ids[0], 'nuevo simulacro', 'dashed=1;', pts=[(1095, 420), (145, 420)])
    d.leyenda(40, 440)
    d.nota('Sin profesor: la evaluación la hacen el juez con IA (rúbrica) y los compañeros (coevaluación).', 520, 470, 600, 40, 12)
    return d


def cvds():
    d = D('cv', 'Esquema del CVDS', 1400, 430)
    d.titulo('Esquema del CVDS de Toga Virtual: modelo lineal (cascada) con prototipo en Diseño Global')
    etapas = [('INICIO', '05/10/2026 – 29/10/2026\n100 h', 'Oportunidad, solución,\nobjetivos, factibilidad y plan'),
              ('ANÁLISIS', '30/10/2026 – 26/11/2026\n108 h', 'Requerimientos, PIECES, contexto,\nprocesos, ISO 9126, evaluación\nformal de aplicaciones'),
              ('DISEÑO GLOBAL', '27/11/2026 – 08/01/2027\n120 h', 'Arquitectura, casos y rúbricas,\nprototipo validado con el piloto'),
              ('IMPLEMENTACIÓN', '11/01/2027 – 04/06/2027\n390 h', 'Configuración, biblioteca de casos,\npruebas con el piloto y\npuesta en producción')]
    prev = None
    for k, (t, f, desc) in enumerate(etapas):
        x = 40 + k * 340
        i = d.v(f'<b>{t}</b><br><font style="font-size:11px">{f.replace(chr(10), "<br>")}</font>', x, 80, 270, 90,
                f'rounded=1;whiteSpace=wrap;html=1;fontSize=14;fillColor={MORADO if k % 2 == 0 else "#9C86F3"};'
                f'fontColor=#FFFFFF;strokeColor=none;{FONT}')
        d.v(desc.replace('\n', '<br>'), x, 190, 270, 90,
            f'rounded=1;whiteSpace=wrap;html=1;fontSize=11;fillColor={MORADO_T};strokeColor={MORADO};{FONT}')
        if prev:
            d.e(prev, i)
        prev = i
    d.v('Hito: entrega del SRS (26/11/2026)', 380, 300, 270, 30,
        f'shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;fontSize=11;fillColor={LIMA};strokeColor=#9AA61B;{FONT}')
    d.v('Hito: defensa del diseño (17/12/2026)', 720, 300, 270, 30,
        f'shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;fontSize=11;fillColor={LIMA};strokeColor=#9AA61B;{FONT}')
    d.v('Hito: lanzamiento con biblioteca de casos (04/06/2027)', 1060, 300, 270, 30,
        f'shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;fontSize=11;fillColor={LIMA};strokeColor=#9AA61B;{FONT}')
    d.nota('Total: 718 h en 8 meses. La Implementación es una sola etapa (sin iteraciones) e incluye la puesta en producción.',
           40, 360, 1300, 30, 12, 'center')
    return d


def contexto():
    d = D('dc', 'Diagrama de contexto', 1500, 1120)
    d.titulo('Diagrama de contexto del SI Toga Virtual')
    SX, SY, SW, SH = 560, 300, 400, 400
    si = d.v('<b>SI Toga Virtual</b><br><font style="font-size:12px">Simulacros de juicio con IA,<br>evaluación y certificación</font>',
             SX, SY, SW, SH, f'rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=22;fillColor={MORADO};fontColor=#FFFFFF;'
                             f'strokeColor=#4B2FC9;strokeWidth=2;{FONT}')
    ent = 'whiteSpace=wrap;html=1;fontSize=13;fontStyle=1;fillColor=#FFFFFF;strokeColor=#222222;strokeWidth=1.5;' + FONT
    est = d.v('Estudiante de último año de Derecho (litigante)', 20, SY, 260, SH, ent)
    ia = d.v('Proveedor de modelos de IA (Google Gemini / OpenAI)', 590, 60, 340, 90, ent)
    li = d.v('LinkedIn (red profesional)', 1240, 300, 240, 120, ent)
    org = d.v('Organizaciones que ofrecen pasantías (firmas, departamentos jurídicos, tribunales)', 1240, 560, 240, 120, ent)
    com = d.v('Compañeros de simulacro (contraparte, testigo, coevaluador)', 520, 940, 300, 90, ent)
    fj = d.v('Fuentes jurídicas públicas (leyes, gacetas, jurisprudencia)', 860, 940, 260, 90, ent)
    lab = 'edgeStyle=none;endArrow=classic;fontSize=10;'

    def H(src, dst, y, txt, entrada):  # flecha horizontal a la altura absoluta y
        fy = (y - SY) / SH
        if entrada:
            d.e(src, dst, txt, lab + f'exitX=1;exitY={fy};entryX=0;entryY={fy};')
        else:
            d.e(src, dst, txt, lab + f'exitX=0;exitY={fy};entryX=1;entryY={fy};')

    flujos_est = [('Datos de inscripción', True), ('Caso, área y rol elegidos', True),
                  ('Intervenciones orales (alegatos y preguntas)', True), ('Autorización para compartir el certificado', True),
                  ('Hechos del caso y desarrollo de la audiencia', False), ('Retroalimentación y calificación por criterio', False),
                  ('Certificado del simulacro', False), ('Reporte de progreso y caso recomendado', False),
                  ('Notificaciones', False)]
    for k, (t, ent_) in enumerate(flujos_est):
        y = SY + 30 + k * 42
        H(est, si, y, t, True) if ent_ else H(si, est, y, t, False)
    # Derecha
    d.e(si, li, 'Datos del certificado<br>(nombre, emisor, fecha, ID, URL)', lab + 'exitX=1;exitY=0.15;entryX=0;entryY=0.5;')
    d.e(si, org, 'Evidencia verificable del<br>simulacro (vía LinkedIn)', lab + 'exitX=1;exitY=0.8;entryX=0;entryY=0.5;')
    # Arriba (IA)
    d.e(si, ia, 'Contexto del caso e<br>intervención transcrita', lab + f'exitX={(680 - SX) / SW};exitY=0;entryX={(680 - 590) / 340};entryY=1;')
    d.e(ia, si, 'Respuesta del juez, testigo<br>o contraparte y evaluación', lab + f'exitX={(840 - 590) / 340};exitY=1;entryX={(840 - SX) / SW};entryY=0;')
    # Abajo (compañeros y fuentes)
    for xx, t, sube, lx in [(600, 'Intervenciones en el rol asignado', True, -0.55), (680, 'Coevaluación (estrellas por criterio)', True, 0.0),
                            (760, 'Hechos del caso según el rol', False, 0.5)]:
        fx_si, fx_c = (xx - SX) / SW, (xx - 520) / 300
        if sube:
            d.e(com, si, t, lab + f'exitX={fx_c};exitY=0;entryX={fx_si};entryY=1;', lx=lx)
        else:
            d.e(si, com, t, lab + f'exitX={fx_si};exitY=1;entryX={fx_c};entryY=0;', lx=lx)
    d.e(fj, si, 'Normas y sentencias<br>para construir casos', lab + f'exitX={(920 - 860) / 260};exitY=0;entryX={(920 - SX) / SW};entryY=1;', lx=0.3)
    d.nota('Cada flujo de entrada es un formulario de captura y cada flujo de salida es un reporte o entregable (requerimientos funcionales).',
           40, 1060, 1400, 30, 11, 'center')
    return d


def jerarquia():
    d = D('jf', 'Jerarquía funcional', 1500, 640)
    d.titulo('Jerarquía funcional de Toga Virtual')
    box = lambda t, x, y, w=200, h=56, f='#FFFFFF', s=MORADO: d.v(
        t, x, y, w, h, f'rounded=0;whiteSpace=wrap;html=1;fontSize=11;fillColor={f};strokeColor={s};strokeWidth=1.5;{FONT}')
    raiz = box('<b>G0 Toga Virtual</b>', 650, 60, 200, 50, MORADO_T)
    niveles = {
        'G1 Práctica de litigio': [('G11 Preparar el simulacro', ['G111 Inscribir estudiante', 'G112 Elegir caso y rol', 'G113 Conformar la sala']),
                                   ('G12 Ensayar la audiencia', ['G121 Alegato de apertura', 'G122 Interrogatorio', 'G123 Objeciones', 'G124 Alegato de cierre'])],
        'G2 Evaluación del desempeño': [('G21 Calificar con rúbrica (juez IA)', []), ('G22 Coevaluar', []),
                                        ('G23 Retroalimentar y recomendar', [])],
        'G3 Certificación y proyección': [('G31 Emitir certificado', []), ('G32 Agregar al perfil de LinkedIn', []),
                                          ('G33 Seguir el progreso', [])],
    }
    xs = [60, 640, 1060]
    for (g, hijos), x in zip(niveles.items(), xs):
        gi = box(f'<b>{g}</b>', x + 60, 150, 220, 50, '#F6F9C8', '#9AA61B')
        d.e(raiz, gi, '', 'endArrow=none;edgeStyle=elbowEdgeStyle;elbow=vertical;')
        for k, (h, nietos) in enumerate(hijos):
            if nietos:
                hx = x + k * 280 - (0 if k == 0 else 20)
                hi = box(h, hx, 240, 220, 46)
                d.e(gi, hi, '', 'endArrow=none;edgeStyle=elbowEdgeStyle;elbow=vertical;')
                for j, n in enumerate(nietos):
                    ni = box(n, hx + 30, 310 + j * 62, 190, 46, '#FFFFFF', GRIS)
                    d.e(hi, ni, '', 'endArrow=none;edgeStyle=orthogonalEdgeStyle;', pts=[(hx + 12, 333 + j * 62)])
            else:
                hi = box(h, x + 60, 240 + k * 70, 220, 50)
                d.e(gi, hi, '', 'endArrow=none;edgeStyle=orthogonalEdgeStyle;', pts=[(x + 40, 175), (x + 40, 265 + k * 70)])
    d.nota('Las hojas son las actividades de negocio que se modelan en los diagramas de actividades P1, P2 y P3.', 40, 590, 1400, 30, 11, 'center')
    return d


def actividades_p1():
    d = D('p1', 'P1 Ensayar una audiencia oral', 1300, 1180)
    d.titulo('P1. Ensayar una audiencia oral (G1)')
    d.nota('<b>Evento disparador:</b> eventual (el estudiante decide practicar) o temporal (recordatorio semanal del portal).  '
           '<b>Requerimientos:</b> RF03–RF07.', 30, 46, 1240, 24, 11)
    L = [('Estudiante litigante', 30), ('Compañeros de simulacro', 450), ('Tribunal simulado (juez, testigos y contraparte): rol automatizado', 870)]
    for t, x in L:
        d.carril(t, x, 80, 400, 1000)
    i0 = d.inicio(217, 130)
    a1 = d.accion('1.1 Elegir caso, área y rol', 125, 180, tag='S')
    q1 = d.decision('¿Hay compañeros disponibles para todos los roles?', 555, 175)
    a2 = d.accion('1.2 Unirse a la sala con el rol asignado', 525, 300, tag='M')
    a3 = d.accion('1.3 Asignar los roles faltantes a personajes con IA', 965, 300, tag='A')
    a4 = d.accion('1.4 Abrir la audiencia y entregar los hechos según el rol', 965, 410, tag='A')
    a5 = d.accion('1.5 Presentar el alegato de apertura', 125, 410, tag='M')
    a6 = d.accion('1.6 Interrogar al testigo', 125, 520, tag='M')
    a7 = d.accion('1.7 Responder según los hechos y la personalidad configurada', 965, 520, tag='A')
    a8 = d.accion('1.8 Contrainterrogar u objetar', 525, 630, tag='M')
    a9 = d.accion('1.9 Admitir o rechazar la pregunta u objeción con justificación', 965, 630, tag='A')
    q2 = d.decision('¿Quedan fases o testigos?', 150, 730)
    a10 = d.accion('1.10 Presentar el alegato de cierre', 125, 860, tag='M')
    a11 = d.accion('1.11 Cerrar la audiencia y pasar a evaluación (P2)', 965, 860, tag='A')
    f = d.fin(1056, 980)
    d.e(i0, a1); d.e(a1, q1); d.e(q1, a2, 'Sí'); d.e(q1, a3, 'No', pts=[(1070, 215)])
    d.e(a2, a4, '', pts=[(630, 380), (1070, 380)]); d.e(a3, a4)
    d.e(a4, a5, '', 'exitX=0;exitY=0.5;entryX=1;entryY=0.5;'); d.e(a5, a6); d.e(a6, a7); d.e(a7, a8, '', pts=[(1070, 605), (630, 605)])
    d.e(a8, a9); d.e(a9, q2, '', pts=[(1070, 715), (225, 715)]); d.e(q2, a6, 'Sí', pts=[(110, 770), (110, 551)])
    d.e(q2, a10, 'No'); d.e(a10, a11); d.e(a11, f)
    d.leyenda(30, 1095)
    d.nota('<b>Tiempos:</b> antes había que reunir a compañeros y profesor (días de espera previa); ahora la espera previa es de 0 a 5 min '
           'porque la IA cubre los roles faltantes. Ejecución: 30 a 45 min por audiencia.', 450, 1100, 820, 60, 10)
    return d


def actividades_p2():
    d = D('p2', 'P2 Evaluar el desempeño', 1300, 1080)
    d.titulo('P2. Evaluar el desempeño del simulacro (G2)')
    d.nota('<b>Evento disparador:</b> transaccional (cierre de la audiencia, actividad 1.11).  <b>Requerimientos:</b> RF08–RF11 y RF15.',
           30, 46, 1240, 24, 11)
    for t, x in [('Estudiante litigante', 30), ('Compañeros de simulacro', 450), ('Evaluador: rol automatizado (juez IA y rúbrica)', 870)]:
        d.carril(t, x, 80, 400, 900)
    i0 = d.inicio(1057, 118)
    b1 = d.accion('2.1 Calificar cada criterio de la rúbrica', 965, 180, tag='A')
    b2 = d.accion('2.2 Coevaluar al litigante con estrellas por criterio', 525, 180, tag='S')
    b3 = d.accion('2.3 Consolidar el puntaje (70 % juez IA + 30 % coevaluación)', 965, 290, tag='A')
    b4 = d.accion('2.4 Generar retroalimentación: fortalezas, errores y recomendaciones', 965, 400, tag='A')
    b5 = d.accion('2.5 Registrar el resultado en el historial del estudiante', 965, 510, tag='A')
    b6 = d.accion('2.6 Revisar la retroalimentación y el reporte de progreso', 125, 510, tag='M')
    b7 = d.accion('2.7 Recomendar el siguiente caso según el criterio más débil', 965, 620, tag='A')
    q = d.decision('¿Puntaje ≥ 70/100?', 990, 720)
    b8 = d.accion('2.8 Repetir el simulacro (vuelve a P1)', 125, 730, tag='M')
    b9 = d.accion('Pasar a certificación (P3)', 965, 850, tag='A')
    f1 = d.fin(216, 850)
    f2 = d.fin(1056, 940)
    fork = d.v('', 600, 156, 520, 6, 'html=1;fillColor=#222222;strokeColor=none;')
    d.e(i0, fork, '', 'edgeStyle=none;exitX=0.5;exitY=1;entryX=0.904;entryY=0;'); d.e(fork, b1, '', 'edgeStyle=none;exitX=0.904;exitY=1;entryX=0.5;entryY=0;'); d.e(fork, b2, '', 'edgeStyle=none;exitX=0.058;exitY=1;entryX=0.5;entryY=0;'); d.e(b1, b3); d.e(b2, b3, '', pts=[(630, 321)]); d.e(b3, b4); d.e(b4, b5)
    d.e(b5, b6); d.e(b5, b7); d.e(b7, q); d.e(q, b8, 'No'); d.e(q, b9, 'Sí'); d.e(b8, f1); d.e(b9, f2)
    d.leyenda(30, 990)
    d.nota('<b>Tiempos:</b> antes la nota dependía del profesor (espera posterior de días); ahora la retroalimentación llega en menos de 60 s '
           'tras el cierre (RNF02).', 450, 995, 820, 60, 10)
    return d


def actividades_p3():
    d = D('p3', 'P3 Certificar y proyectar', 1300, 1000)
    d.titulo('P3. Certificar el simulacro y proyectarlo en LinkedIn (G3)')
    d.nota('<b>Evento disparador:</b> transaccional (se registra un resultado aprobado, actividad 2.5 con puntaje ≥ 70).  '
           '<b>Requerimientos:</b> RF12–RF14.', 30, 46, 1240, 24, 11)
    for t, x in [('Emisor de la constancia: rol automatizado', 30), ('Estudiante litigante', 450),
                 ('Organización que ofrece pasantías', 870)]:
        d.carril(t, x, 80, 400, 800)
    i0 = d.inicio(217, 130)
    c1 = d.accion('3.1 Emitir el certificado (caso, área, rol, puntaje, fecha e ID)', 125, 180, tag='A')
    c2 = d.accion('3.2 Enviar el certificado por correo y notificar', 125, 290, tag='A')
    c3 = d.accion('3.3 Pulsar «Compartir en LinkedIn»', 525, 290, tag='M')
    c4 = d.accion('3.4 Abrir el formulario «Licencias y certificaciones» con los datos precargados', 125, 400, w=230, h=70, tag='A')
    c5 = d.accion('3.5 Confirmar y guardar en el perfil', 525, 410, tag='M')
    c6 = d.accion('3.6 Consultar el perfil y verificar la evidencia', 965, 520, tag='M')
    c7 = d.accion('3.7 Postularse a una pasantía con la evidencia visible', 525, 630, tag='M')
    c8 = d.accion('3.8 Contactar al estudiante', 965, 630, tag='M')
    f = d.fin(616, 780)
    d.e(i0, c1); d.e(c1, c2); d.e(c2, c3); d.e(c3, c4, '', pts=[(630, 380), (240, 380)]); d.e(c4, c5)
    d.e(c5, c6, '', pts=[(630, 500), (1070, 500)]); d.e(c5, c7); d.e(c6, c8); d.e(c7, f); d.e(c8, f, '', pts=[(1070, 794)])
    d.leyenda(30, 900)
    d.nota('<b>Tiempos:</b> antes el estudiante grababa, transfería y redactaba la publicación (≈ 30 a 60 min por simulacro); ahora '
           'el certificado está listo en menos de 5 min y compartirlo toma menos de 1 min.', 450, 905, 820, 60, 10)
    return d


def gantt(did, name, filas, inicio, fin, titulo, ancho_dia):
    dias = (fin - inicio).days + 1
    x0, y0, rh = 360, 90, 36
    w = x0 + dias * ancho_dia + 140
    d = D(did, name, int(w), y0 + len(filas) * rh + 120)
    d.titulo(titulo)
    d.v('Actividad', 20, y0 - 34, x0 - 30, 30, f'text;html=1;fontStyle=1;fontSize=12;align=left;verticalAlign=middle;{FONT}')
    # Escala por semana o mes
    cur = inicio
    while cur <= fin:
        x = x0 + (cur - inicio).days * ancho_dia
        d.v(cur.strftime('%d/%m'), x - 20, y0 - 30, 46, 22, f'text;html=1;fontSize=9;align=center;fontColor=#555555;{FONT}')
        d.v('', x, y0 - 6, 1, len(filas) * rh + 6, 'line;html=1;strokeColor=#DDDDDD;direction=south;')
        cur = date.fromordinal(cur.toordinal() + (7 if dias < 80 else 14))
    for k, (t, a, b, horas) in enumerate(filas):
        y = y0 + k * rh
        d.v(t, 20, y, x0 - 30, rh - 6, f'text;html=1;whiteSpace=wrap;fontSize=10;align=left;verticalAlign=middle;{FONT}')
        xa = x0 + (a - inicio).days * ancho_dia
        wb = max(((b - a).days + 1) * ancho_dia, 6)
        d.v('', xa, y + 6, wb, rh - 16, f'rounded=1;html=1;fillColor={MORADO if k % 2 == 0 else "#9C86F3"};strokeColor=none;')
        d.v(horas, xa + wb + 6, y + 4, 80, rh - 12, f'text;html=1;fontSize=10;align=left;verticalAlign=middle;fontColor=#333333;{FONT}')
    return d


def D_(s):
    dd, mm, aa = s.split('/')
    return date(int(aa), int(mm), int(dd))


def gantt_general():
    filas = [('Inicio', D_('05/10/2026'), D_('29/10/2026'), '100 h'),
             ('Análisis', D_('30/10/2026'), D_('26/11/2026'), '108 h'),
             ('Diseño Global', D_('27/11/2026'), D_('08/01/2027'), '120 h'),
             ('Implementación (incluye puesta en producción)', D_('11/01/2027'), D_('04/06/2027'), '390 h')]
    return gantt('ga', 'Gantt general', filas, D_('05/10/2026'), D_('04/06/2027'),
                 'Planificación general del proyecto (718 h)', 4)


ACT_ANALISIS = [
    ('1. Revisar las correcciones del Documento de Visión', '30/10/2026', '03/11/2026', 10),
    ('2. Consultar a la profesora sobre el alcance de la automatización', '05/11/2026', '05/11/2026', 3),
    ('3. Investigar la conexión SimLab–LinkedIn y alternativas de puente', '06/11/2026', '12/11/2026', 20),
    ('4. Definir requerimientos funcionales y no funcionales', '10/11/2026', '15/11/2026', 16),
    ('5. Elaborar el diagrama de contexto y la jerarquía funcional', '13/11/2026', '16/11/2026', 8),
    ('6. Clasificar los requerimientos con PIECES', '15/11/2026', '17/11/2026', 8),
    ('7. Modelar los procesos con diagramas de actividades', '16/11/2026', '19/11/2026', 12),
    ('8. Clasificar los RNF según ISO 9126 y definir actores', '18/11/2026', '20/11/2026', 6),
    ('9. Evaluar formalmente las aplicaciones', '17/11/2026', '21/11/2026', 12),
    ('10. Actualizar la planificación del proyecto', '21/11/2026', '22/11/2026', 5),
    ('11. Validar los requerimientos con el grupo piloto', '22/11/2026', '23/11/2026', 4),
    ('12. Revisar y unificar el SRS', '23/11/2026', '25/11/2026', 4),
    ('13. Entregar el SRS', '26/11/2026', '26/11/2026', 0),
]


def gantt_analisis():
    filas = [(t, D_(a), D_(b), f'{h} h') for t, a, b, h in ACT_ANALISIS]
    return gantt('gb', 'Gantt Análisis', filas, D_('30/10/2026'), D_('26/11/2026'),
                 'Planificación detallada de la etapa de Análisis (108 h)', 26)


ACT_INICIO = [
    ('1. Definir el mercado y formular hipótesis de problemas', '05/10/2026', '15/10/2026', 25),
    ('2. Entrevistar a estudiantes de último año (validación)', '16/10/2026', '16/10/2026', 9),
    ('3. Identificar y documentar la oportunidad', '17/10/2026', '20/10/2026', 14),
    ('4. Investigar y preseleccionar las aplicaciones', '19/10/2026', '22/10/2026', 12),
    ('5. Definir solución, objetivos, alcance y limitaciones', '21/10/2026', '24/10/2026', 13),
    ('6. Evaluar la factibilidad de la solución', '24/10/2026', '25/10/2026', 7),
    ('7. Definir el marco de trabajo del proyecto', '24/10/2026', '25/10/2026', 8),
    ('8. Planificar el proyecto', '25/10/2026', '27/10/2026', 8),
    ('9. Revisar y unificar el Documento de Visión', '27/10/2026', '28/10/2026', 4),
    ('10. Entregar el Documento de Visión', '29/10/2026', '29/10/2026', 0),
]


def gantt_inicio():
    filas = [(t, D_(a), D_(b), f'{h} h') for t, a, b, h in ACT_INICIO]
    return gantt('gi', 'Gantt Inicio', filas, D_('05/10/2026'), D_('29/10/2026'),
                 'Planificación detallada de la etapa de Inicio (100 h)', 30)


DIAGRAMAS = [
    ('Figura 1 - Flujo de valor', flujo_valor, 'Flujo de valor de Toga Virtual (DV y SRS)'),
    ('Figura 2 - Esquema del CVDS', cvds, 'Esquema del CVDS (DV y SRS)'),
    ('Figura 3 - Diagrama de contexto', contexto, 'Diagrama de contexto (SRS)'),
    ('Figura 4 - Jerarquia funcional', jerarquia, 'Jerarquía funcional (SRS)'),
    ('Figura 5 - P1 Ensayar audiencia', actividades_p1, 'Diagrama de actividades P1 (DV Apéndice D y SRS)'),
    ('Figura 6 - P2 Evaluar desempeno', actividades_p2, 'Diagrama de actividades P2 (DV Apéndice D y SRS)'),
    ('Figura 7 - P3 Certificar y proyectar', actividades_p3, 'Diagrama de actividades P3 (DV Apéndice D y SRS)'),
    ('Figura A1 - Gantt general', gantt_general, 'Gantt de la planificación general (DV y SRS)'),
    ('Figura B1 - Gantt Inicio', gantt_inicio, 'Gantt de la etapa de Inicio (DV)'),
    ('Figura B1 - Gantt Analisis', gantt_analisis, 'Gantt de la etapa de Análisis (SRS)'),
]


def main():
    os.makedirs(OUT, exist_ok=True)
    enlaces = {}
    md = ['# Enlaces draw.io de las figuras (Toga Virtual)', '',
          'Cada enlace abre el diagrama editable en diagrams.net; el diagrama va dentro del propio enlace. '
          'Los archivos `.drawio` de esta carpeta tienen el mismo contenido.', '']
    for nombre, fn, desc in DIAGRAMAS:
        x = fn().xml()
        with open(os.path.join(OUT, nombre + '.drawio'), 'w', encoding='utf-8') as fh:
            fh.write(x)
        url_r, url_u = enlace(x), enlace_repo(nombre)
        enlaces[nombre] = url_r if len(url_r) <= LIMITE_WORD else url_u
        md += [f'## {nombre}', '', f'{desc}.', '', '- Autocontenido (funciona sin internet del repo):', '', url_r, '',
               '- Desde el repositorio (requiere subir esta carpeta a GitHub):', '', url_u, '']
    with open(os.path.join(OUT, 'Enlaces draw.io.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(md))
    import json
    with open(os.path.join(OUT, 'enlaces.json'), 'w', encoding='utf-8') as fh:
        json.dump(enlaces, fh, ensure_ascii=False, indent=1)
    print('\n'.join(f'{k}: {len(v)} car.' for k, v in enlaces.items()))


if __name__ == '__main__':
    main()
