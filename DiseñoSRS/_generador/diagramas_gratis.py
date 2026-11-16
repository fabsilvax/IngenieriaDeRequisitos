# -*- coding: utf-8 -*-
"""Diagramas de la versión con licencias gratuitas (SimLab Free + TalentLMS Free + IA gratuita).
Reutiliza el CVDS y los Gantt de la versión Ultimate. Uso: python -X utf8 diagramas_gratis.py"""
import os
import diagramas as dg
from diagramas import D, MORADO, MORADO_T, LIMA, GRIS, FONT

SUB = 'Gratuita'
dg.OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', SUB, 'Diagramas'))
dg.RAW = 'https://raw.githubusercontent.com/fabsilvax/IngenieriaDeRequisitos/main/Dise%C3%B1oSRS/Gratuita/Diagramas/'


def flujo_valor():
    d = D('fv', 'Flujo de valor Toga Virtual (gratuita)', 1500, 560)
    d.titulo('Flujo de valor de Toga Virtual (licencias gratuitas): del simulacro a la evidencia en LinkedIn')
    bandas = [('TalentLMS Free', 30, 230, '#F6F9C8', '#9AA61B'),
              ('SimLab VR Studio Free (sala de 3)', 270, 230, '#EFDCFF', MORADO),
              ('IA gratuita (Gemini)', 510, 230, '#FFFFFF', GRIS),
              ('TalentLMS Free', 750, 460, '#F6F9C8', '#9AA61B'),
              ('LinkedIn (entorno)', 1250, 220, '#FFFFFF', GRIS)]
    for t, x, w, f, s in bandas:
        d.v(t, x, 60, w, 330, f'rounded=1;arcSize=6;html=1;verticalAlign=top;fontStyle=1;fontSize=12;fillColor={f};'
                               f'strokeColor={s};dashed=1;{FONT}')
    pasos = [('Inscribirse, elegir caso y recibir rol y expediente', 50, 'S'),
             ('Ensayar la audiencia (litigante, juez y contraparte) y grabarla', 290, 'M'),
             ('Retroalimentación con puntaje por criterio y recomendación', 530, 'S'),
             ('Coevaluación de los compañeros (encuesta de rúbrica)', 770, 'S'),
             ('Prueba de fundamentos autocalificada y certificado automático (≥ 70)', 1000, 'A'),
             ('«Agregar al perfil»: formulario precargado; el estudiante confirma', 1270, 'S')]
    ids = [d.accion(t, x, 140, 180, 120, tag) for t, x, tag in pasos]
    for a, b in zip(ids, ids[1:]):
        d.e(a, b)
    org = d.v('Firmas, departamentos jurídicos y tribunales consultan la evidencia; el estudiante se postula a pasantías',
              1270, 290, 180, 90, f'rounded=1;whiteSpace=wrap;html=1;fontSize=11;fillColor=#FFFFFF;strokeColor={GRIS};dashed=1;{FONT}')
    d.e(ids[-1], org)
    rep = d.accion('Reporte de progreso por estudiante y por caso', 1000, 290, 200, 70, 'A')
    d.e(ids[4], rep)
    d.e(rep, ids[0], 'siguiente caso', 'dashed=1;', pts=[(1100, 420), (140, 420)])
    d.leyenda(40, 440)
    d.nota('Sin profesor: evalúan la IA (retroalimentación) y los compañeros (coevaluación); la prueba la califica el portal.',
           520, 470, 640, 40, 12)
    return d


def contexto():
    d = D('dc', 'Diagrama de contexto (gratuita)', 1500, 1120)
    d.titulo('Diagrama de contexto del SI Toga Virtual (licencias gratuitas)')
    SX, SY, SW, SH = 560, 300, 400, 400
    si = d.v('<b>SI Toga Virtual</b><br><font style="font-size:12px">Simulacros de juicio, evaluación<br>y certificación</font>',
             SX, SY, SW, SH, f'rounded=1;arcSize=12;whiteSpace=wrap;html=1;fontSize=22;fillColor={MORADO};fontColor=#FFFFFF;'
                             f'strokeColor=#4B2FC9;strokeWidth=2;{FONT}')
    ent = 'whiteSpace=wrap;html=1;fontSize=13;fontStyle=1;fillColor=#FFFFFF;strokeColor=#222222;strokeWidth=1.5;' + FONT
    est = d.v('Estudiante de último año de Derecho (litigante)', 20, SY, 260, SH, ent)
    ia = d.v('Modelo de IA de apoyo (Google Gemini, nivel gratuito)', 590, 60, 340, 90, ent)
    li = d.v('LinkedIn (red profesional)', 1240, 300, 240, 120, ent)
    org = d.v('Organizaciones que ofrecen pasantías (firmas, departamentos jurídicos, tribunales)', 1240, 560, 240, 120, ent)
    com = d.v('Compañeros de simulacro (juez y contraparte)', 520, 940, 300, 90, ent)
    fj = d.v('Fuentes jurídicas públicas (leyes, gacetas, jurisprudencia)', 860, 940, 260, 90, ent)
    lab = 'edgeStyle=none;endArrow=classic;fontSize=10;'

    def H(src, dst, y, txt, entrada):
        fy = (y - SY) / SH
        if entrada:
            d.e(src, dst, txt, lab + f'exitX=1;exitY={fy};entryX=0;entryY={fy};')
        else:
            d.e(src, dst, txt, lab + f'exitX=0;exitY={fy};entryX=1;entryY={fy};')

    flujos = [('Datos de inscripción', True), ('Caso, área y rol elegidos', True), ('Enlace de la grabación del simulacro', True),
              ('Respuestas de la prueba de fundamentos', True), ('Autorización para compartir el certificado', True),
              ('Expediente, guion de rol y enlace de la sala', False), ('Retroalimentación de la IA y resultado de la prueba', False),
              ('Certificado del simulacro', False), ('Reporte de progreso y notificaciones', False)]
    for k, (t, e) in enumerate(flujos):
        y = SY + 30 + k * 42
        H(est, si, y, t, True) if e else H(si, est, y, t, False)
    d.e(si, li, 'Datos del certificado<br>(nombre, emisor, fecha, ID, URL)', lab + 'exitX=1;exitY=0.15;entryX=0;entryY=0.5;')
    d.e(si, org, 'Evidencia verificable del<br>simulacro (vía LinkedIn)', lab + 'exitX=1;exitY=0.8;entryX=0;entryY=0.5;')
    d.e(si, ia, 'Grabación y rúbrica<br>(consentimiento de los 3)', lab + f'exitX={(680 - SX) / SW};exitY=0;entryX={(680 - 590) / 340};entryY=1;')
    d.e(ia, si, 'Puntaje por criterio, retroalimentación<br>y criterio a reforzar', lab + f'exitX={(840 - 590) / 340};exitY=1;entryX={(840 - SX) / SW};entryY=0;')
    for xx, t, sube, lx in [(620, 'Coevaluación (encuesta de rúbrica)', True, -0.4), (760, 'Expediente y guion según el rol', False, 0.5)]:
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
    d = D('jf', 'Jerarquía funcional (gratuita)', 1500, 640)
    d.titulo('Jerarquía funcional de Toga Virtual (licencias gratuitas)')
    box = lambda t, x, y, w=200, h=56, f='#FFFFFF', s=MORADO: d.v(
        t, x, y, w, h, f'rounded=0;whiteSpace=wrap;html=1;fontSize=11;fillColor={f};strokeColor={s};strokeWidth=1.5;{FONT}')
    raiz = box('<b>G0 Toga Virtual</b>', 650, 60, 200, 50, MORADO_T)
    niveles = {
        'G1 Práctica de litigio': [('G11 Preparar el simulacro', ['G111 Inscribir estudiante', 'G112 Elegir caso y rol', 'G113 Conformar la sala de 3']),
                                   ('G12 Ensayar la audiencia', ['G121 Alegato de apertura', 'G122 Interrogatorio', 'G123 Objeciones', 'G124 Alegato de cierre'])],
        'G2 Evaluación del desempeño': [('G21 Retroalimentar con IA', []), ('G22 Coevaluar', []), ('G23 Calificar prueba de fundamentos', [])],
        'G3 Certificación y proyección': [('G31 Emitir certificado', []), ('G32 Agregar al perfil de LinkedIn', []), ('G33 Seguir el progreso', [])],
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
    d = D('p1', 'P1 Ensayar una audiencia oral (gratuita)', 1300, 1180)
    d.titulo('P1. Ensayar una audiencia oral (G1)')
    d.nota('<b>Evento disparador:</b> eventual (el estudiante decide practicar) o temporal (recordatorio semanal del portal).  '
           '<b>Requerimientos:</b> RF03–RF06.', 30, 46, 1240, 24, 11)
    for t, x in [('Estudiante litigante', 30), ('Compañeros: juez y contraparte', 450), ('Portal de aprendizaje: rol automatizado', 870)]:
        d.carril(t, x, 80, 400, 1000)
    i0 = d.inicio(217, 130)
    a1 = d.accion('1.1 Elegir caso, área y rol (rotación entre los tres)', 125, 180, tag='S')
    a2 = d.accion('1.2 Inscribir al caso y enviar expediente, guion de rol y enlace de la sala', 965, 180, w=210, h=76, tag='A')
    a3 = d.accion('1.3 Unirse a la sala de SimLab con su rol', 525, 300, tag='M')
    a4 = d.accion('1.4 Presentar el alegato de apertura y comenzar la grabación', 125, 410, tag='M')
    a5 = d.accion('1.5 Interrogar a la contraparte (testigo según el guion)', 125, 520, tag='M')
    a6 = d.accion('1.6 Contrainterrogar y objetar', 525, 520, tag='M')
    a7 = d.accion('1.7 Admitir o rechazar la objeción como juez', 525, 630, tag='M')
    q = d.decision('¿Quedan fases o preguntas?', 150, 730)
    a8 = d.accion('1.8 Presentar el alegato de cierre y detener la grabación', 125, 860, tag='M')
    a9 = d.accion('1.9 Registrar el enlace de la grabación en el curso del caso', 965, 860, tag='S')
    f = d.fin(1056, 980)
    d.e(i0, a1); d.e(a1, a2, '', pts=[(335, 211), (335, 160), (1070, 160)]); d.e(a2, a3, '', pts=[(1070, 280), (630, 280)])
    d.e(a3, a4, '', pts=[(630, 380), (230, 380)]); d.e(a4, a5); d.e(a5, a6); d.e(a6, a7); d.e(a7, q, '', pts=[(630, 715), (225, 715)])
    d.e(q, a5, 'Sí', pts=[(110, 770), (110, 551)]); d.e(q, a8, 'No'); d.e(a8, a9); d.e(a9, f)
    d.leyenda(30, 1095)
    d.nota('<b>Tiempos:</b> el portal envía el expediente y el enlace de la sala al instante; la audiencia dura 30 a 45 min. '
           'Se necesitan tres estudiantes a la vez (límite de la sala gratuita), pero ya no hace falta un profesor.', 450, 1100, 820, 60, 10)
    return d


def actividades_p2():
    d = D('p2', 'P2 Evaluar el desempeño (gratuita)', 1300, 1140)
    d.titulo('P2. Evaluar el desempeño del simulacro (G2)')
    d.nota('<b>Evento disparador:</b> transaccional (se registra la grabación, actividad 1.9).  <b>Requerimientos:</b> RF07–RF10.',
           30, 46, 1240, 24, 11)
    for t, x in [('Estudiante litigante', 30), ('Compañeros: juez y contraparte', 450), ('Evaluador automatizado: IA y portal', 870)]:
        d.carril(t, x, 80, 400, 960)
    i0 = d.inicio(217, 118)
    b1 = d.accion('2.1 Enviar la grabación y la rúbrica a la IA', 125, 170, tag='S')
    b2 = d.accion('2.2 Generar puntaje por criterio, fortalezas, errores y criterio a reforzar', 965, 170, w=210, h=76, tag='A')
    b3 = d.accion('2.3 Completar la encuesta de coevaluación', 525, 290, tag='S')
    b4 = d.accion('2.4 Registrar las respuestas de coevaluación', 965, 290, tag='A')
    b5 = d.accion('2.5 Revisar la retroalimentación de la IA y de los compañeros', 125, 410, tag='M')
    b6 = d.accion('2.6 Responder la prueba de fundamentos del caso', 125, 520, tag='M')
    b7 = d.accion('2.7 Calificar la prueba y mostrar el resultado', 965, 520, tag='A')
    b8 = d.accion('2.8 Registrar el resultado en el historial del estudiante', 965, 630, tag='A')
    q = d.decision('¿Prueba ≥ 70/100?', 990, 730)
    b9 = d.accion('2.9 Repasar el expediente y repetir la prueba', 125, 740, tag='M')
    b10 = d.accion('Pasar a certificación (P3)', 965, 860, tag='A')
    f1 = d.fin(216, 870)
    f2 = d.fin(1056, 960)
    d.e(i0, b1); d.e(b1, b2, '', pts=[(335, 201), (335, 160), (1070, 160)]); d.e(b2, b3, '', pts=[(1070, 270), (630, 270)])
    d.e(b3, b4); d.e(b4, b5, '', pts=[(1070, 385), (230, 385)]); d.e(b5, b6); d.e(b6, b7); d.e(b7, b8); d.e(b8, q)
    d.e(q, b9, 'No'); d.e(q, b10, 'Sí'); d.e(b9, f1); d.e(b10, f2)
    d.leyenda(30, 1050)
    d.nota('<b>Tiempos:</b> antes la nota dependía del profesor (espera de días); ahora la retroalimentación de la IA llega en '
           'menos de 10 min y la prueba se califica al instante (RNF01, RNF02).', 450, 1055, 820, 60, 10)
    return d


def actividades_p3():
    d = D('p3', 'P3 Certificar y proyectar (gratuita)', 1300, 1000)
    d.titulo('P3. Certificar el simulacro y proyectarlo en LinkedIn (G3)')
    d.nota('<b>Evento disparador:</b> transaccional (caso completo: grabación registrada, coevaluación recibida y prueba ≥ 70).  '
           '<b>Requerimientos:</b> RF11–RF12, RF15.', 30, 46, 1240, 24, 11)
    for t, x in [('Emisor de la constancia: rol automatizado', 30), ('Estudiante litigante', 450), ('Organización que ofrece pasantías', 870)]:
        d.carril(t, x, 80, 400, 800)
    i0 = d.inicio(217, 130)
    c1 = d.accion('3.1 Emitir el certificado (caso, área, rol, fecha e ID)', 125, 180, tag='A')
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


NUEVOS = {'Figura 1 - Flujo de valor': (flujo_valor, 'Flujo de valor de Toga Virtual, versión gratuita'),
          'Figura 3 - Diagrama de contexto': (contexto, 'Diagrama de contexto, versión gratuita'),
          'Figura 4 - Jerarquia funcional': (jerarquia, 'Jerarquía funcional, versión gratuita'),
          'Figura 5 - P1 Ensayar audiencia': (actividades_p1, 'Diagrama de actividades P1, versión gratuita'),
          'Figura 6 - P2 Evaluar desempeno': (actividades_p2, 'Diagrama de actividades P2, versión gratuita'),
          'Figura 7 - P3 Certificar y proyectar': (actividades_p3, 'Diagrama de actividades P3, versión gratuita')}

dg.DIAGRAMAS = [(n, NUEVOS[n][0] if n in NUEVOS else fn, NUEVOS[n][1] if n in NUEVOS else desc) for n, fn, desc in dg.DIAGRAMAS]

if __name__ == '__main__':
    dg.main()
