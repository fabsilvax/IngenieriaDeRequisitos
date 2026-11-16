# -*- coding: utf-8 -*-
"""SRS de Toga Virtual con licencias gratuitas. Uso: python -X utf8 srs_gratis.py"""
import os
os.environ['TV_SUBDIR'] = 'Gratuita'
from estilo import Doc, RAIZ, ENLACES
from referencias import REF
from requisitos_gratis import RF, RNF, ISO
from diagramas import ACT_ANALISIS

d = Doc('Toga Virtual', 'SRS — versión con licencias gratuitas', fecha='noviembre de 2026')

# ------------------------------------------------------------------ 1
d.titulo('Introducción')
d.p('Este documento especifica los requerimientos de **Toga Virtual**, la solución informática que integra un simulador de '
    'juicios en realidad virtual, un modelo de IA y una plataforma de gestión del aprendizaje para que el estudiante de último '
    'año de Derecho ensaye audiencias, reciba una evaluación sin depender de un profesor y lleve a LinkedIn una credencial '
    'verificable de cada caso completado. Sigue la estructura recomendada por el estándar IEEE 830, adaptada al proyecto '
    '{{ieee830}}, y reúne los resultados de la etapa de Análisis {{analisis1,analisis2}}.')
d.p('Parte de las correcciones del Documento de Visión. La revisión señaló que el flujo de valor no tenía un alcance real de '
    'automatización: el estudiante grababa, transfería y publicaba cada simulacro a mano, y la evaluación dependía del profesor. '
    'Se investigó si SimLab podía enviar sus simulacros a LinkedIn: no puede en ninguna edición {{simlab_precio,simlab_eval}}. '
    'Además, el equipo decidió no pagar licencias, así que se trabaja con la edición gratuita de SimLab, que no incluye IA, '
    'exportación ni integración con plataformas de cursos y reúne a tres participantes {{simlab_precio,simlab_video}}. '
    'El puente se construye con TalentLMS, que califica la prueba, emite la credencial y llena el formulario de LinkedIn '
    '{{talent_linkedin,linkedin_boton}}, y con un modelo de IA gratuito que retroalimenta a partir de la grabación '
    '{{gemini_precio}}.')
d.sub('Definiciones')
d.tabla(['Término', 'Significado'],
        [('LMS', 'Sistema de gestión del aprendizaje: inscribe usuarios, organiza cursos, registra resultados y emite certificados.'),
         ('Rúbrica', 'Criterios con los que se califica el desempeño del litigante (cinco criterios de 0 a 20 puntos).'),
         ('Coevaluación', 'Calificación que dan el juez y la contraparte al litigante mediante una encuesta con los criterios de la rúbrica.'),
         ('Prueba de fundamentos', 'Prueba autocalificada sobre las normas y la jurisprudencia del caso.'),
         ('[A] / [S] / [M]', 'Acción automatizada por el sistema / semiautomatizada / manual.')],
        [4.0, 11.0], 'Definiciones usadas en el documento.', tam=8.5)

# ------------------------------------------------------------------ 2
d.titulo('Objetivos')
d.sub('Objetivo general')
d.p('Desarrollar una solución informática integrada, conformada por una aplicación Legal Tech de simulación de juicios en realidad '
    'virtual y una plataforma generalista de gestión del aprendizaje, apoyadas por un modelo de IA, que apoye a los estudiantes '
    'de último año de Derecho en tres actividades: el ensayo de audiencias orales, la evaluación de su desempeño y la '
    'certificación verificable de esa práctica ante quienes ofrecen pasantías.')
d.sub('Objetivos específicos')
objs = [
    ('OE1', 'Automatizar la preparación y el registro de simulacros de audiencia oral en salas de tres participantes.',
     'Inscripción en el caso, asignación rotativa de roles, entrega del expediente, el guion y el enlace de la sala, y registro de la grabación.'),
    ('OE2', 'Automatizar la evaluación del desempeño del estudiante sin intervención docente.',
     'Retroalimentación de la IA con puntaje por criterio, coevaluación de los compañeros, prueba de fundamentos autocalificada y registro del resultado.'),
    ('OE3', 'Automatizar la emisión de credenciales verificables por caso completado y su incorporación al perfil de LinkedIn.',
     'Certificado automático, notificación por correo y formulario de LinkedIn precargado que el estudiante confirma.'),
    ('OE4', 'Proveer reportes de progreso e indicadores de uso de la solución.',
     'Historial por estudiante, casos completados, tasa de aprobación y credenciales compartidas, medidos en el grupo piloto.'),
]
for k, o, a in objs:
    d.p(f'**{k}. {o}**', sangria=False, antes=6).paragraph_format.keep_with_next = True
    d.p(f'**Alcance:** {a}', sangria=False, antes=0, tam=11)

# ------------------------------------------------------------------ 3
d.titulo('Marco metodológico')
d.p('El proyecto sigue un **modelo lineal (cascada) con prototipo en Diseño Global** {{mcconnell,pressman,metodologias}}. Los '
    'requerimientos se estabilizan en Análisis porque la solución se configura sobre herramientas existentes cuyo alcance ya '
    'se conoce. En Diseño Global se valida con el grupo piloto un prototipo con un caso completo. La Implementación es una sola '
    'etapa, sin iteraciones, e incluye la puesta en producción: la solución sale al mercado con una biblioteca de casos de '
    'distintas áreas ya configurada.')
d.figura('Figura 2 - Esquema del CVDS', 'Esquema del CVDS de Toga Virtual.', ancho=14)
d.p('En esta etapa de Análisis se usaron las técnicas del curso en el orden recomendado: diagrama de contexto, PIECES, '
    'jerarquía funcional, diagramas de actividades UML (se eligió un solo estándar de procesos) y la clasificación de los '
    'requerimientos no funcionales según la ISO 9126 {{analisis1,analisis2,iso9126,uml}}.', tam=11)

# ------------------------------------------------------------------ 4
d.titulo('Planificación')
d.sub('Planificación general')
d.tabla(['Etapa', 'Inicio', 'Fin', 'Horas', 'Roles involucrados'],
        [('Inicio', '05/10/2026', '29/10/2026', '100', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Análisis', '30/10/2026', '26/11/2026', '108', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Diseño Global', '27/11/2026', '08/01/2027', '120', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Implementación (incluye puesta en producción)', '11/01/2027', '04/06/2027', '390', 'Analista, Arquitecto de Software, Desarrollador'),
         ('**Total**', '', '', '**718**', '')],
        [3.9, 2.4, 2.4, 1.6, 4.7], 'Planificación general corregida: sin iteraciones ni etapa de Transición.', centrar=(1, 2, 3))
d.figura('Figura A1 - Gantt general', 'Diagrama de Gantt de la planificación general.')
d.sub('Planificación detallada de la etapa de Análisis')
reparto = ['A 4, AS 3, D 3', 'A 1, AS 1, D 1', 'A 6, AS 6, D 8', 'A 8, AS 4, D 4', 'A 3, AS 3, D 2', 'A 4, AS 2, D 2',
           'A 4, AS 4, D 4', 'A 2, AS 2, D 2', 'A 4, AS 4, D 4', 'A 2, AS 2, D 1', 'A 2, AS 1, D 1', 'A 2, AS 1, D 1', '—']
d.tabla(['Actividad', 'Inicio', 'Fin', 'Horas', 'Horas por rol'],
        [(t, a, b, f'{h} h', r) for (t, a, b, h), r in zip(ACT_ANALISIS, reparto)] + [('**Total**', '', '', '**108 h**', '')],
        [5.5, 2.4, 2.4, 1.6, 3.1], 'Actividades de la etapa de Análisis (A: Analista, AS: Arquitecto de Software, D: Desarrollador).',
        centrar=(1, 2, 3))
d.figura('Figura B1 - Gantt Analisis', 'Diagrama de Gantt de la etapa de Análisis.')

# ------------------------------------------------------------------ 5
d.titulo('Evaluación formal de las aplicaciones')
d.p('Cada aplicación se compara con las alternativas comerciales encontradas en la investigación, con criterios ponderados '
    'que salen de las actividades a apoyar. La escala va de 1 (no cumple o no está documentado públicamente) a 5 (cumple '
    'por completo). La evaluación la hizo el equipo completo; por indicación de la profesora, el equipo de tres integrantes '
    'no se divide en parejas.')
d.sub('Aplicación especializada (Legal Tech)')
crit_e = [('E1', 'Audiencia multiusuario', 20), ('E2', 'Personajes con IA jurídica', 20), ('E3', 'Evaluación del desempeño', 15),
          ('E4', 'Exportación de resultados por estándar', 10), ('E5', 'Casos propios sin programar', 15), ('E6', 'Costo para el piloto', 20)]
alt_e = [('SimLab Ultimate (educativa)', [5, 5, 5, 5, 5, 2]), ('SimLab Free', [3, 1, 3, 1, 3, 5]), ('MockTrial-Online', [1, 4, 2, 1, 1, 5]),
         ('Virtual-Speech', [2, 3, 3, 1, 2, 2]), ('Virtway', [5, 1, 1, 1, 2, 2])]


def matriz(criterios, alternativas, titulo):
    cab = ['Criterio', 'Peso'] + [a for a, _ in alternativas]
    filas = []
    for k, (cid, nom, w) in enumerate(criterios):
        filas.append([f'{cid}. {nom}', f'{w} %'] + [str(v[k]) for _, v in alternativas])
    tot = [sum(w * v[k] for k, (_, _, w) in enumerate(criterios)) / 100 for _, v in alternativas]
    filas.append(['**Total ponderado**', '**100 %**'] + [f'**{t:.2f}**'.replace('.', ',') for t in tot])
    n = len(alternativas)
    d.tabla(cab, filas, [4.6, 1.3] + [(15 - 5.9) / n] * n, titulo, tam=8, centrar=tuple(range(1, n + 2)))
    return tot


matriz(crit_e, alt_e, 'Matriz de evaluación de la aplicación especializada.')
d.p('**Decisión.** SimLab Ultimate lidera en lo técnico, pero cuesta $499,50 al año con el descuento educativo {{simlab_precio,simlab_edu}} '
    'y el equipo no cuenta con presupuesto para licencias; por eso se descarta por restricción presupuestal, no por calidad. Entre '
    'las opciones sin costo, **SimLab Free** obtiene el mayor puntaje (2,80 frente a 2,55 de MockTrialOnline) y es la única que permite '
    'una sala compartida con casos propios. Se acepta lo que renuncia: no trae agentes de IA, exportación ni integración LMS, pone '
    'una marca de agua en las escenas y sus archivos no se abren luego en la edición Pro {{simlab_precio,simlab_free}}. El equipo conoce la '
    'ruta de mejora: pasar a Ultimate cuando haya presupuesto devolvería el juez y los testigos con IA y la exportación xAPI '
    '{{simlab_precio,simlab_ia}}.', sangria=False, tam=11)
d.lista([
    '**SimLab Free** ofrece escenas 3D, cuestionarios y encuestas {{simlab_precio}} y colaboración de tres participantes en lentes, PC '
    'y teléfono {{simlab_video,simlab_collab}}; es de uso personal y educativo {{simlab_licencia}}.',
    '**MockTrialOnline** tiene juez, contraparte y testigos con IA en el navegador, pero sus más de 30 casos son predefinidos, la '
    'práctica es individual y no documenta exportación de resultados {{mocktrial}}.',
    '**VirtualSpeech** ofrece juegos de rol con IA en realidad virtual para habilidades blandas, con escenarios propios como '
    'complemento pagado y precio por cotización {{virtualspeech}}.',
    '**Virtway** ofrece una sala virtual compartida con avatares, sin IA ni evaluación documentadas {{virtway}}.',
])
d.p('**Riesgo con el enunciado.** El enunciado pide que la aplicación especializada incorpore modelos de IA jurídica. Con SimLab '
    'Free la IA no está dentro del simulador: Gemini retroalimenta la grabación con instrucciones preparadas {{gemini_precio}}. '
    'Hay que confirmar con la profesora si esto cumple el requisito.', sangria=False, tam=11)
d.sub('Aplicación generalista')
crit_g = [('G1', 'Prueba autocalificada y registro de resultados', 25), ('G2', 'Emite la credencial automáticamente', 20),
          ('G3', 'Lleva la credencial a LinkedIn precargada', 20), ('G4', 'Reportes de progreso', 15), ('G5', 'Costo para el piloto', 10),
          ('G6', 'Sin servidor propio ni restricción por país', 10)]
alt_g = [('TalentLMS', [5, 5, 5, 4, 5, 5]), ('Moodle', [4, 4, 3, 4, 4, 2]), ('Certifier', [1, 4, 5, 1, 5, 5]), ('LinkedIn (opción del DV)', [1, 1, 3, 1, 5, 5])]
matriz(crit_g, alt_g, 'Matriz de evaluación de la aplicación generalista.')
d.lista([
    '**TalentLMS** tiene un plan gratuito de 5 usuarios y 10 cursos {{talent_precio}}; emite el certificado al completar el curso y '
    'el botón «Compartir en LinkedIn» llena nombre, emisor y fecha {{talent_linkedin}}. Pendiente: confirmar que el plan gratuito '
    'incluye certificados y reportes básicos.',
    '**Moodle** tiene coevaluación entre pares con el Taller e insignias abiertas, pero exige servidor propio {{moodle}}.',
    '**Certifier** emite credenciales con «Add to LinkedIn» (250 al año sin costo), pero no recibe ni evalúa resultados {{certifier}}.',
    '**LinkedIn**, la generalista del Documento de Visión, no evalúa ni emite credenciales: el estudiante tenía que cargar todo a '
    'mano. Pasa a ser el entorno donde se muestra la credencial {{linkedin_boton}}.',
])
d.sub('Beneficios tangibles esperados')
d.tabla(['Indicador', 'Antes', 'Con Toga Virtual (gratuita)'],
        [('Participación del profesor en el simulacro', 'Necesario como juez y evaluador', 'No necesario'),
         ('Espera para conseguir con quién practicar', 'Días (compañeros y profesor)', 'Sin cambio: se necesitan 3 estudiantes'),
         ('Tiempo hasta recibir la evaluación', 'Días (depende del profesor)', 'Menos de 10 min (RNF01, RNF02)'),
         ('Tiempo para publicar la evidencia', '30 a 60 min (grabar, transferir, redactar)', 'Menos de 5 min (RNF03)'),
         ('Costo anual por estudiante', '$240 (entrenador de oratoria con IA) {{yoodli}}', '$35,58 en el piloto; $39,26 con 40 estudiantes'),
         ('Evidencia verificable en el perfil', 'No existe', 'Una credencial por caso completado')],
        [5.0, 5.0, 5.0], 'Beneficios tangibles estimados (se medirán con RF14 en el piloto).')

# ------------------------------------------------------------------ 6
d.titulo('Lista general de requerimientos')
d.p('Un requerimiento es una acción automatizable en la solución {{analisis1}}. Los funcionales salen de las actividades del '
    'estudiante (diagramas de actividades y jerarquía funcional) y los no funcionales, de la necesidad de integrar bien los '
    'componentes técnicos. La columna «Origen» enlaza cada requerimiento con la actividad o la hoja de la jerarquía de la que proviene.')
d.sub('Requerimientos funcionales')
d.tabla(['ID', 'Requerimiento', 'Objetivo', 'Prioridad', 'Origen'], [(i, t, o, p, org) for i, t, _, o, p, org in RF],
        [1.3, 8.9, 1.5, 1.6, 1.7], 'Requerimientos funcionales.', tam=8.5, centrar=(0, 2, 3, 4))
d.sub('Requerimientos no funcionales')
d.tabla(['ID', 'Requerimiento'], [(i, t) for i, t, _ in RNF], [1.5, 13.5], 'Requerimientos no funcionales.', tam=8.5, centrar=(0,))

# ------------------------------------------------------------------ 7
d.titulo('Clasificación PIECES')
cols = ['P', 'I', 'Ec', 'C', 'Ef', 'S']
filas = [[i, t] + ['X' if c in cat else '' for c in cols] for i, t, cat, *_ in RF]
filas += [[i, t] + ['X' if c in cat else '' for c in cols] for i, t, cat in RNF]
d.p('Cada requerimiento se marca en una sola familia (funcional o no funcional). P = Performance, I = Información, '
    'Ec = Economía, C = Control, Ef = Eficiencia, S = Servicios {{analisis1}}.', tam=11)
d.tabla(['ID', 'Requerimiento', 'P', 'I', 'Ec', 'C', 'Ef', 'S'], filas, [1.3, 9.5, 0.7, 0.7, 0.7, 0.7, 0.7, 0.7],
        'Cuadro PIECES.', tam=7.5, centrar=(0, 2, 3, 4, 5, 6, 7))
n_i = sum('I' in r[2] for r in RF)
n_ie = sum({'I', 'Ec'} <= r[2] for r in RF)
n_e = sum('Ec' in r[2] for r in RF)
cnt = {c: sum(c in r[2] for r in RNF) for c in ('P', 'C', 'Ef', 'S')}
d.p(f'**Análisis.** De los {len(RF)} requerimientos funcionales, {n_i} son de Información y {n_e} de Economía; {n_ie} son '
    f'a la vez de Información y de Economía, es decir, automatizan una actividad y producen un beneficio medible: entrega '
    f'inmediata del expediente (RF04), retroalimentación sin docente (RF07), prueba autocalificada (RF09), credencial sin '
    f'trámite manual (RF11, RF12) y seguimiento del progreso (RF13). Los {len(RNF)} no funcionales se reparten en Performance '
    f'({cnt["P"]}), Control ({cnt["C"]}), Eficiencia ({cnt["Ef"]}) y Servicios ({cnt["S"]}) y justifican la elección de los '
    f'recursos técnicos.', tam=11)

# ------------------------------------------------------------------ 8
d.titulo('Diagrama de contexto')
d.p('El dueño del sistema es Toga Virtual; su entorno son el estudiante litigante, los compañeros de simulacro, el modelo de IA de '
    'apoyo, LinkedIn, las organizaciones que ofrecen pasantías y las fuentes jurídicas públicas con las que se construyen los '
    'casos {{analisis2}}. Cada flujo de entrada es un formulario de captura y cada flujo de salida, un reporte o entregable.')
d.figura('Figura 3 - Diagrama de contexto', 'Diagrama de contexto del SI Toga Virtual.')
flujos = [('Estudiante litigante', 'Entrada', 'Datos de inscripción', 'Formulario', 'RF01'),
          ('Estudiante litigante', 'Entrada', 'Caso, área y rol elegidos', 'Formulario', 'RF03'),
          ('Estudiante litigante', 'Entrada', 'Enlace de la grabación del simulacro', 'Formulario', 'RF06'),
          ('Estudiante litigante', 'Entrada', 'Respuestas de la prueba de fundamentos', 'Prueba', 'RF09'),
          ('Estudiante litigante', 'Entrada', 'Autorización para compartir el certificado', 'Formulario (LinkedIn)', 'RF12'),
          ('Estudiante litigante', 'Salida', 'Expediente, guion de rol y enlace de la sala', 'Correo', 'RF04'),
          ('Estudiante litigante', 'Salida', 'Retroalimentación de la IA y resultado de la prueba', 'Reporte', 'RF07, RF09'),
          ('Estudiante litigante', 'Salida', 'Certificado del simulacro', 'Documento', 'RF11'),
          ('Estudiante litigante', 'Salida', 'Reporte de progreso y notificaciones', 'Reporte y correo', 'RF13, RF15'),
          ('Compañeros', 'Entrada', 'Coevaluación (encuesta de rúbrica)', 'Formulario', 'RF08'),
          ('Compañeros', 'Salida', 'Expediente y guion según el rol', 'Correo', 'RF04'),
          ('Modelo de IA', 'Salida', 'Grabación y rúbrica (con consentimiento)', 'Solicitud', 'RF07'),
          ('Modelo de IA', 'Entrada', 'Puntaje por criterio, retroalimentación y criterio a reforzar', 'Respuesta', 'RF07'),
          ('LinkedIn', 'Salida', 'Datos del certificado (nombre, emisor, fecha, ID, URL)', 'Formulario precargado', 'RF12'),
          ('Organizaciones', 'Salida', 'Evidencia verificable del simulacro', 'Credencial en el perfil', 'RF11, RF12'),
          ('Fuentes jurídicas', 'Entrada', 'Normas y sentencias para construir casos', 'Insumo', 'RF02')]
d.tabla(['Entidad', 'Sentido', 'Flujo', 'Tipo', 'RF'], flujos, [3.0, 1.7, 5.6, 2.6, 2.1], 'Flujos del diagrama de contexto.',
        tam=8, centrar=(1, 4))

# ------------------------------------------------------------------ 9
d.titulo('Procesos de negocio')
d.sub('Jerarquía funcional')
d.p('La jerarquía divide la solución en tres procesos (práctica, evaluación y certificación) y llega hasta las actividades '
    'que se automatizan como un todo; sirve además como referencia del esquema de navegación {{analisis2}}.')
d.figura('Figura 4 - Jerarquia funcional', 'Jerarquía funcional de Toga Virtual.')
d.sub('Diagramas de actividades')
d.p('Se eligió el estándar UML de diagramas de actividades {{uml}}. Los carriles representan roles del negocio, no '
    'componentes técnicos {{analisis2}}. Los carriles marcados como «rol automatizado» son funciones que antes cumplía un '
    'profesor (juez, evaluador) o el propio estudiante (emisor de la evidencia) y que ahora asume la solución. Cada acción '
    'lleva su identificador y la marca de lo que se automatiza.')
d.figura('Figura 5 - P1 Ensayar audiencia', 'P1. Ensayar una audiencia oral.', ancho=14)
d.figura('Figura 6 - P2 Evaluar desempeno', 'P2. Evaluar el desempeño del simulacro.', ancho=14)
d.figura('Figura 7 - P3 Certificar y proyectar', 'P3. Certificar el simulacro y proyectarlo en LinkedIn.', ancho=14)
d.sub('Qué se automatiza realmente')
d.p('La tabla resume, por proceso, las acciones que pasan a hacerse solas, las que el sistema prepara para que la persona '
    'confirme y las que siguen siendo manuales porque son la práctica misma, o porque la edición gratuita no las integra.')
auto = [('P1', 'Eventual (el estudiante decide practicar) o temporal (recordatorio semanal)', '1.2', '1.1, 1.9', '1.3–1.8', 'Entrega al instante'),
        ('P2', 'Transaccional (se registra la grabación)', '2.2, 2.4, 2.7, 2.8', '2.1, 2.3', '2.5, 2.6, 2.9', 'Días → < 10 min'),
        ('P3', 'Transaccional (caso completo)', '3.1, 3.2, 3.4', '—', '3.3, 3.5–3.8', '30–60 min → < 5 min')]
d.tabla(['Proceso', 'Evento disparador', '[A] Automatizadas', '[S] Semiautomatizadas', '[M] Manuales', 'Espera / tiempo'], auto,
        [1.6, 3.4, 2.6, 2.3, 2.5, 2.6], 'Acciones automatizadas por proceso.', tam=8, centrar=(0,))
d.p('Lo que **no** se automatiza, a propósito: litigar (es la habilidad que se entrena), coevaluar (es el juicio de los pares) y '
    'confirmar la credencial en LinkedIn, porque la plataforma exige que el titular del perfil la autorice {{linkedin_boton}}. '
    'Lo que no se automatiza por el límite de la edición gratuita: enviar la grabación a la IA y registrar su enlace; con la edición '
    'Ultimate de SimLab estos pasos serían automáticos.', tam=11)

# ------------------------------------------------------------------ 10
d.titulo('Clasificación ISO 9126')
d.p('Los requerimientos no funcionales se clasifican según las características y subcaracterísticas de calidad del modelo '
    'ISO/IEC 9126-1 {{iso9126,analisis1}}.')
todos = set(i for i, *_ in RNF)
cubiertos = set(x.strip() for *_, ids, _d in ISO for x in ids.split(','))
assert todos == cubiertos, todos ^ cubiertos
d.tabla(['Característica', 'Subcaracterística', 'Requerimientos', 'Aporte a la solución'], ISO, [2.8, 3.2, 3.6, 5.4],
        'Requerimientos no funcionales según la ISO 9126.', tam=8.5)

# ------------------------------------------------------------------ 11
d.titulo('Actores')
d.p('Los actores primarios son los roles de personas del mercado que usan la solución; salen del diagrama de contexto y de '
    'los carriles de los diagramas de actividades {{analisis3}}. No hay profesor: la evaluación la hacen la IA, los '
    'compañeros y el portal.')
d.tabla(['ID', 'Actor', 'Transacciones', 'Reportes y consultas'],
        [('A01', 'Estudiante litigante', 'Inscribirse, elegir caso y rol, ensayar la audiencia, enviar la grabación a la IA, responder '
                                         'la prueba, compartir el certificado en LinkedIn.',
          'Retroalimentación de la IA, resultado de la prueba, historial, reporte de progreso, certificados.'),
         ('A02', 'Estudiante compañero (juez o contraparte)', 'Unirse a la sala con un rol, intervenir, resolver objeciones, coevaluar al litigante.',
          'Expediente y guion según su rol.')],
        [1.2, 3.4, 5.2, 5.2], 'Actores primarios.', tam=8.5, centrar=(0,))
d.p('Como actores secundarios, que no forman parte del mercado, quedan el **administrador del portal**, que configura casos, '
    'usuarios, prueba, encuesta y plantilla del certificado, y el **soporte técnico** (RNF19). Las organizaciones que '
    'ofrecen pasantías no usan el sistema: consultan la credencial en LinkedIn.', tam=11)

ref_ancla = d.marcador()
d.referencias(REF, ancla=ref_ancla)

d.titulo('Apéndice. Enlaces de los diagramas')
d.p('Todas las figuras se editan en draw.io. Cada leyenda incluye el enlace «Abrir en draw.io»; los archivos .drawio y los '
    'enlaces completos están en la carpeta DiseñoSRS/Gratuita/Diagramas del proyecto.', tam=11)
filas = [((n.split(' - ', 1)[1] if ' - ' in n else n), '') for n in ENLACES]
t = d.tabla(['Diagrama', 'Enlace'], filas, [7.5, 7.5], 'Enlaces draw.io de las figuras.', tam=9)
for fila, nombre in zip(t.rows[1:], ENLACES):
    d.hipervinculo(fila.cells[1].paragraphs[0], 'Abrir en draw.io', ENLACES[nombre], 9)

out = os.path.join(RAIZ, 'DiseñoSRS', 'Gratuita', 'SRS - Toga Virtual (licencias gratuitas).docx')
os.makedirs(os.path.dirname(out), exist_ok=True)
print(d.guardar(out))
