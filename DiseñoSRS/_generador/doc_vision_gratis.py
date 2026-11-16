# -*- coding: utf-8 -*-
"""Documento de Visión de Toga Virtual con licencias gratuitas. Uso: python -X utf8 doc_vision_gratis.py"""
import os
os.environ['TV_SUBDIR'] = 'Gratuita'
from estilo import Doc, RAIZ
from referencias import REF
from diagramas import ACT_INICIO

d = Doc('Toga Virtual', 'Documento de Visión — versión con licencias gratuitas', fecha='noviembre de 2026')

# ---------------------------------------------------------------- 1
d.titulo('Declaración de oportunidad')
d.p('El estudiante de último año de Derecho está en la transición entre la formación académica y el ejercicio profesional. '
    'Para titularse debe completar su carga académica, el servicio comunitario y las prácticas profesionales o pasantías '
    '{{pensum,pasantias}}, y antes de enfrentar una audiencia real necesita ensayar en un entorno controlado, igual que la '
    'formación médica usa simuladores antes de atender a un paciente. La simulación judicial le permite aplicar la teoría, '
    'desarrollar la oratoria, la argumentación y el pensamiento crítico sin poner en riesgo un caso verdadero {{monterroso,leon}}.')
d.p('Esa preparación práctica tiene tres limitaciones que comparten los estudiantes de cualquier universidad:')
d.lista([
    '**Pocas oportunidades de práctica oral.** La formación se apoya en la teoría y en casos escritos. Para ensayar un '
    'alegato o un interrogatorio hacen falta compañeros que hagan de juez y de contraparte, y reunirlos en la agenda de último '
    'año, que se reparte entre clases, oficina y trabajo de calle, es difícil {{entrevista}}.',
    '**Retroalimentación tardía y dependiente del docente.** Cuando hay simulacro, la evaluación llega días después y '
    'depende de que un profesor esté disponible {{entrevista,leon}}.',
    '**Práctica invisible para los empleadores.** Lo que el estudiante ensaya no queda registrado como evidencia '
    'verificable; su perfil muestra solo las materias cursadas y la búsqueda de pasantías sigue dependiendo de la red de '
    'contactos personales {{entrevista,aulacm}}.',
], numerada=True)
d.p('En consecuencia, el estudiante llega a su primera pasantía o a su primera audiencia sin haber ensayado el rol de '
    'litigante en simulacros frecuentes, y sin una forma de demostrar a las firmas de abogados, a los departamentos jurídicos '
    'y a los tribunales las competencias que ya desarrolló {{entrevista,pasantias}}.')
d.p('Frente a esta problemática se identifica una oportunidad de negocio: integrar, a partir de la evaluación de soluciones '
    'comerciales con licencia gratuita, un flujo de valor que permita al estudiante ensayar audiencias con dos compañeros, '
    'recibir una retroalimentación y una evaluación sin esperar a un docente y convertir cada caso completado en una credencial '
    'verificable en LinkedIn, donde la consultan quienes ofrecen pasantías {{legaltech,aulacm}}. Los beneficios esperados son cuatro:')
d.lista(['Práctica de litigio frecuente y sin riesgo, desde lentes de realidad virtual, PC o teléfono.',
         'Retroalimentación objetiva, con puntaje por criterio de una IA y coevaluación de los compañeros.',
         'Evidencia verificable de competencias en el perfil profesional, emitida sin trámites manuales.',
         'Mayor visibilidad ante firmas de abogados, departamentos jurídicos y tribunales.'])

# ---------------------------------------------------------------- 2
d.titulo('Solución informática propuesta')
d.p('La solución, **Toga Virtual**, integra dos aplicaciones comerciales con licencia gratuita bajo un modelo de consultoría de '
    'Tecnologías de la Información {{legaltech}}, apoyadas por un modelo de IA: una aplicación especializada Legal Tech, donde '
    'ocurre la práctica, y una aplicación generalista que administra al estudiante, califica la prueba, emite la credencial y la '
    'lleva a LinkedIn.')
d.lista([
    '**Aplicación especializada: SimLab VR Studio, edición gratuita.** Permite crear sin programar salas de audiencia virtuales '
    'con escenas 3D, cuestionarios y encuestas {{simlab_precio}}, para uso personal y educativo {{simlab_licencia}}. La '
    'colaboración gratuita reúne al anfitrión y a dos invitados, es decir, tres participantes {{simlab_video}}, en lentes '
    'Meta Quest, PC, Mac, Android e iOS {{simlab_collab,quest_viewer}}. La edición gratuita no incluye agentes de IA, '
    'exportación ni integración con plataformas de cursos, y pone una marca de agua en cada escena {{simlab_precio,simlab_free}}.',
    '**Modelo de IA de apoyo: Google Gemini, nivel gratuito.** Recibe la grabación del simulacro junto con la rúbrica y devuelve el '
    'puntaje por criterio, las fortalezas, los errores y el criterio a reforzar. Admite audio y video como entrada, no cuesta '
    'en su nivel gratuito y está disponible en Venezuela {{gemini_precio,gemini_region}}. Cumple el papel del juez con IA que '
    'sí trae la edición Ultimate de SimLab, pero sin integrarse al simulador.',
    '**Aplicación generalista: TalentLMS, plan gratuito.** Plataforma de cursos en la nube con cinco usuarios y diez cursos sin '
    'costo {{talent_precio}}. Cada caso es un curso: entrega el expediente, recibe la encuesta de coevaluación, califica la '
    'prueba de fundamentos, emite el certificado y ofrece el botón «Compartir en LinkedIn», que llena el formulario de '
    'certificaciones con nombre, emisor y fecha {{talent_linkedin}}.',
])
d.p('LinkedIn no se configura como tercera aplicación: es el entorno donde el estudiante ya tiene su perfil y donde las '
    'organizaciones lo consultan. El botón «Agregar al perfil» es gratuito y no requiere aprobación {{linkedin_boton}}.')
d.p('En el flujo de valor (Figura 1) el estudiante se inscribe en un caso y recibe el expediente y su rol; ensaya la audiencia en '
    'SimLab con dos compañeros y la graba {{quest_grabar,quest_transfer}}; la IA devuelve la retroalimentación y los '
    'compañeros coevalúan; el estudiante responde la prueba de fundamentos, que el portal califica; si obtiene 70 de 100, '
    'el portal emite el certificado, y el estudiante lo confirma en LinkedIn. Las marcas [A], [S] y [M] indican qué hace el '
    'sistema y qué hace la persona; en ningún paso interviene un profesor.')
d.figura('Figura 1 - Flujo de valor', 'Flujo de valor de Toga Virtual con licencias gratuitas.')

# ---------------------------------------------------------------- 3
d.titulo('Objetivos')
d.sub('Objetivo general')
d.p('Desarrollar una solución informática integrada, conformada por una aplicación Legal Tech de simulación de juicios en realidad '
    'virtual y una plataforma generalista de gestión del aprendizaje, apoyadas por un modelo de IA, que apoye a los estudiantes '
    'de último año de Derecho en tres actividades: el ensayo de audiencias orales, la evaluación de su desempeño y la '
    'certificación verificable de esa práctica ante quienes ofrecen pasantías.')
d.sub('Objetivos específicos')
objs = [
    ('Automatizar la preparación y el registro de simulacros de audiencia oral en salas de tres participantes.',
     'Inscripción en el caso, asignación rotativa de roles, entrega del expediente, el guion y el enlace de la sala, '
     'y registro de la grabación.'),
    ('Automatizar la evaluación del desempeño del estudiante sin intervención docente.',
     'Retroalimentación de la IA con puntaje por criterio a partir de la grabación, coevaluación de los compañeros, prueba de '
     'fundamentos autocalificada y registro del resultado.'),
    ('Automatizar la emisión de credenciales verificables por caso completado y su incorporación al perfil de LinkedIn.',
     'Certificado automático, notificación por correo y formulario de LinkedIn precargado que el estudiante solo confirma.'),
    ('Proveer reportes de progreso e indicadores de uso de la solución.',
     'Historial por estudiante, casos completados, tasa de aprobación y credenciales compartidas, medidos en el grupo piloto.'),
]
for k, (o, a) in enumerate(objs, 1):
    d.p(f'**{k}. {o}**', sangria=False, antes=6).paragraph_format.keep_with_next = True
    d.p(f'**Alcance:** {a}', sangria=False, antes=0, tam=11)
d.sub('Limitaciones')
d.lista([
    'La interfaz, los casos y la documentación se elaboran en español.',
    'El grupo piloto se forma con estudiantes de último año de Derecho de la UCAB; el mercado de la solución no se limita a '
    'una universidad ni a un país.',
    'Los casos son ficticios o anonimizados: no gestionan expedientes reales ni sustituyen las pasantías exigidas {{pasantias}}.',
    'Cada sala de SimLab admite tres participantes: un litigante, un juez y una contraparte que rotan de rol {{simlab_video}}.',
    'La edición gratuita de SimLab no trae personajes con IA, exportación ni integración con plataformas de cursos, muestra una '
    'marca de agua y sus escenas no se pueden abrir luego en la edición Pro {{simlab_precio,simlab_free}}.',
    'El plan gratuito de TalentLMS limita el piloto a cinco usuarios y diez cursos (casos) {{talent_precio}}.',
    'La retroalimentación de la IA depende de un modelo gratuito y de sus límites de uso {{gemini_precio}}.',
    'LinkedIn solo agrega la credencial al perfil con la autorización del estudiante {{linkedin_boton}}.',
], numerada=True)

# ---------------------------------------------------------------- 4
d.titulo('Cuadro de factibilidad')
fact = [
    ('Operacional – Funcional\n20 %',
     'Cubre las tres actividades del objetivo general. SimLab da la sala de audiencia {{simlab_precio}}; TalentLMS automatiza '
     'la prueba, el certificado y su paso a LinkedIn {{talent_linkedin}}; la IA aporta la retroalimentación. Se automatiza menos '
     'que con la edición Ultimate: litigar, coevaluar, enviar la grabación a la IA y autorizar la publicación siguen siendo de la persona.',
     '4/5\n(4 × 0,20) = 0,80'),
    ('Operacional – Política\n20 %',
     'Probabilidad de aceptación alta: el estudiante ya usa LinkedIn y busca pasantías por contactos {{entrevista}}, y la '
     'solución no le cuesta nada. Riesgos: la realidad virtual es nueva para la mayoría (se mitiga con PC y teléfono) y hay que '
     'reunir a tres estudiantes a la vez, que son escasos en último año {{entrevista}}.', '4/5\n(4 × 0,20) = 0,80'),
    ('Técnica – TI\n15 %',
     'Recursos disponibles sin costo: SimLab Free {{simlab_licencia}}, TalentLMS Free {{talent_precio}} y Gemini {{gemini_precio,gemini_region}}. '
     'Pendientes: la edición gratuita no exporta ni integra IA, de modo que la unión de las aplicaciones es manual y semiautomática; '
     'hay que validar en Diseño Global el límite de tres participantes y que el plan gratuito de TalentLMS permita certificados.',
     '3/5\n(3 × 0,15) = 0,45'),
    ('Técnica – RRHH\n15 %',
     'El equipo de tres ingenieros cubre análisis, configuración y pruebas. El alcance exige construir una escena y un caso por área, '
     'la rúbrica, la prueba, la encuesta y las instrucciones de la IA; el equipo no ha usado antes SimLab ni TalentLMS, por lo que se '
     'reservan horas de aprendizaje en Implementación.', '4/5\n(4 × 0,15) = 0,60'),
    ('Económica – Desarrollo\n10 %', '$4.257,74 para 718 horas de trabajo; licencias sin costo (Apéndice C).', '4/5\n(4 × 0,10) = 0,40'),
    ('Económica – Mantenimiento anual\n20 %',
     '$142,32 al año (24 h de soporte). El costo es de $35,58 por estudiante en el piloto y de $39,26 con 40 estudiantes, frente a '
     '$240 de un entrenador de oratoria con IA que no evalúa contenido jurídico {{yoodli}} (Apéndice C).', '5/5\n(5 × 0,20) = 1,00'),
    ('**Total estimado de factibilidad**', '', '**4,05/5**\n**81 %**'),
]
d.tabla(['Factibilidad', 'Análisis', 'Valor'], fact, [3.0, 9.6, 2.4], 'Cuadro de factibilidad del proyecto.', centrar=(2,), tam=8.5)

# ---------------------------------------------------------------- 5
d.titulo('Marco de trabajo')
d.p('Se adopta un **modelo lineal (cascada) con prototipo en Diseño Global** {{mcconnell,pressman,metodologias}}. Los '
    'requisitos se estabilizan en Análisis porque la solución se configura sobre herramientas existentes cuyo alcance ya '
    'se conoce. En Diseño Global se valida con el grupo piloto un prototipo con un caso completo. La Implementación es una sola '
    'etapa, sin iteraciones, e incluye la puesta en producción: la solución sale al mercado con una biblioteca de casos de '
    'distintas áreas ya configurada.')
d.figura('Figura 2 - Esquema del CVDS', 'Esquema del CVDS de Toga Virtual.', ancho=13.5)
d.lista(['**Inicio:** oportunidad, solución, objetivos, factibilidad y planificación.',
         '**Análisis:** requerimientos clasificados con PIECES e ISO 9126, diagrama de contexto, procesos y evaluación formal de las aplicaciones.',
         '**Diseño Global:** diseño de la integración SimLab–IA–TalentLMS–LinkedIn, de los casos y las rúbricas, y prototipo validado.',
         '**Implementación:** configuración de cuatro casos por área, plantilla de certificado, pruebas con el grupo piloto, guía de uso y lanzamiento.'])

ref_ancla = d.marcador()

# ---------------------------------------------------------------- Apéndices
d.titulo('Apéndice A. Planificación general')
d.tabla(['Etapa', 'Inicio', 'Fin', 'Horas', 'Roles involucrados'],
        [('Inicio', '05/10/2026', '29/10/2026', '100', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Análisis', '30/10/2026', '26/11/2026', '108', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Diseño Global', '27/11/2026', '08/01/2027', '120', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Implementación (incluye puesta en producción)', '11/01/2027', '04/06/2027', '390', 'Analista, Arquitecto de Software, Desarrollador'),
         ('**Total**', '', '', '**718**', '')],
        [3.9, 2.4, 2.4, 1.6, 4.7], 'Planificación general por etapa.', prefijo='A1', centrar=(1, 2, 3))
d.figura('Figura A1 - Gantt general', 'Diagrama de Gantt de la planificación general.', prefijo='A1')

d.titulo('Apéndice B. Planificación detallada de la etapa de Inicio')
rep = {25: 'A 10 h, AS 8 h, D 7 h', 9: 'A 3 h, AS 3 h, D 3 h', 14: 'A 7 h, AS 4 h, D 3 h', 12: 'A 3 h, AS 4 h, D 5 h',
       13: 'A 5 h, AS 4 h, D 4 h', 7: 'A 4 h, AS 1 h, D 2 h', 8: 'A 3 h, AS 3 h, D 2 h', 4: 'A 2 h, AS 1 h, D 1 h', 0: '—'}
filas = []
for k, (t, a, b, h) in enumerate(ACT_INICIO):
    r = rep[h] if not (h == 8 and k == 7) else 'A 3 h, AS 2 h, D 3 h'
    filas.append((t, a, b, f'{h} h', r))
d.tabla(['Actividad', 'Inicio', 'Fin', 'Horas', 'Horas por rol'], filas, [5.3, 2.4, 2.4, 1.6, 3.3],
        'Actividades de la etapa de Inicio (A: Analista, AS: Arquitecto de Software, D: Desarrollador).', prefijo='B1', centrar=(1, 2, 3))
d.figura('Figura B1 - Gantt Inicio', 'Diagrama de Gantt de la etapa de Inicio.', prefijo='B1')

d.titulo('Apéndice C. Desglose del costo total')
d.sub('Costo total de desarrollo')
d.tabla(['Rol o recurso', 'Horas', 'Costo por hora', 'Total (USD)'],
        [('Arquitecto de Software', '232', '$5,93 {{civ}}', '$1.375,76'), ('Analista', '234', '$5,93', '$1.387,62'),
         ('Desarrollador', '252', '$5,93', '$1.494,36'),
         ('SimLab VR Studio, edición gratuita {{simlab_licencia}}', '', '', '$0,00'),
         ('TalentLMS, plan Free {{talent_precio}}', '', '', '$0,00'),
         ('Google Gemini, nivel gratuito {{gemini_precio}}', '', '', '$0,00'),
         ('**Total de desarrollo**', '**718**', '', '**$4.257,74**')],
        [7.0, 1.6, 2.6, 2.8], 'Costo total de desarrollo.', prefijo='C1', centrar=(1, 2, 3))
d.sub('Costo anual de mantenimiento')
d.tabla(['Recurso', 'Plan', 'Costo anual (USD)'],
        [('SimLab VR Studio', 'Free', '$0,00'), ('TalentLMS', 'Free (hasta 5 usuarios)', '$0,00'), ('Google Gemini', 'Nivel gratuito', '$0,00'),
         ('Soporte técnico', '2 h/mes × 12 meses × $5,93', '$142,32'), ('**Total anual**', '', '**$142,32**')],
        [5.0, 6.0, 3.5], 'Costo anual de mantenimiento.', prefijo='C2', centrar=(2,))
d.sub('Costo frente al retorno')
d.p('En el piloto, el soporte de $142,32 al año equivale a **$35,58 por estudiante** (4 estudiantes). Al pasar al mercado con 40 '
    'estudiantes se necesita TalentLMS Core, de $1.428 al año {{talent_precio}}, y el costo sube a ($1.428 + $142,32) / 40 = '
    '**$39,26 por estudiante al año**. Como referencia, un entrenador de oratoria con IA cuesta $240 al año por persona y no '
    'evalúa contenido jurídico {{yoodli}}. El retorno para el estudiante es tangible: la evaluación llega en menos de '
    '10 minutos en lugar de días, y publicar la evidencia pasa de 30–60 minutos de trabajo manual a menos de 5 minutos. '
    'Con la edición gratuita no se reduce la espera para reunir a los compañeros: se necesitan tres estudiantes a la vez.')

d.titulo('Apéndice D. Documentación de las actividades de negocio')
d.p('Se modelan con diagramas de actividades UML {{uml}}. Cada acción lleva su identificador y una marca que indica qué se '
    'automatiza: **[A]** la realiza el sistema, **[S]** el sistema la prepara y la persona confirma, **[M]** la realiza la '
    'persona. Los carriles con «rol automatizado» son funciones que antes cumplía un profesor o el propio estudiante y que '
    'ahora asume la solución.')
d.sub('Actividad 1. Ensayar una audiencia oral (aplicación especializada)')
d.figura('Figura 5 - P1 Ensayar audiencia', 'Actividad 1: ensayar una audiencia oral.', ancho=13.5, prefijo='D1')
d.sub('Actividad 2. Evaluar el desempeño (IA y aplicación generalista)')
d.figura('Figura 6 - P2 Evaluar desempeno', 'Actividad 2: evaluar el desempeño del simulacro.', ancho=13.5, prefijo='D2')
d.sub('Actividad 3. Certificar y proyectar el simulacro (aplicación generalista)')
d.figura('Figura 7 - P3 Certificar y proyectar', 'Actividad 3: certificar el simulacro y proyectarlo en LinkedIn.', ancho=13.5, prefijo='D3')

d.titulo('Apéndice E. Usuarios potenciales para el grupo piloto')
d.p('El piloto requiere al menos cuatro estudiantes de último año (séptimo a décimo semestre) y una cuenta de administración; así se '
    'ajusta al plan gratuito de TalentLMS (cinco usuarios) y permite rotar los roles de las salas de tres. Se eligen estudiantes que '
    'ya buscan pasantías y que participaron en el levantamiento de información {{entrevista}}.')
d.tabla(['Usuario', 'Semestre', 'Contacto trazable', 'Justificación', 'Evidencia'],
        [('Santiago Ángel', 'Último año', 'POR COMPLETAR (correo o LinkedIn)', 'Entrevistado el 16/10/2026; experiencia en pasantía corporativa.', 'Captura de aceptación'),
         ('David Palacios', 'Último año', 'POR COMPLETAR (correo o LinkedIn)', 'Entrevistado el 16/10/2026; busca pasantía en firma.', 'Captura de aceptación'),
         ('POR COMPLETAR', '', '', '', ''), ('POR COMPLETAR', '', '', '', '')],
        [2.8, 1.8, 3.4, 4.6, 2.4], 'Usuarios potenciales del grupo piloto.', prefijo='E1')
d.resaltar_pendiente('Pendiente del equipo: completar los contactos, conseguir dos usuarios más, adjuntar las capturas de '
                     'aceptación y confirmar el apellido de Santiago (Ángel o Rangel).')

d.titulo('Apéndice F. Cuadro comparativo de opciones para la aplicación generalista')
d.tabla(['Aplicación', 'Prueba autocalificada y registro', 'Certificado y LinkedIn', 'Plan sin costo', 'Restricciones'],
        [('**TalentLMS** (elegida)', 'Sí, pruebas y encuestas con reportes {{talent_precio}}', 'Certificado automático y «Compartir en LinkedIn» precargado {{talent_linkedin}}', '5 usuarios, 10 cursos', 'Ninguna conocida'),
         ('Moodle', 'Sí, con el Taller de coevaluación {{moodle}}', 'Insignias Open Badges', 'Software libre', 'Requiere servidor propio'),
         ('Certifier', 'No evalúa', '«Add to LinkedIn» y verificación {{certifier}}', '250 credenciales/año', 'No evalúa'),
         ('LinkedIn', 'No', 'Es el destino, no el emisor {{aulacm}}', 'Básico', 'Ninguna en Venezuela')],
        [2.6, 3.4, 3.8, 2.4, 2.8], 'Opciones para la aplicación generalista.', prefijo='F1')

d.referencias(REF, ancla=ref_ancla)
out = os.path.join(RAIZ, 'DiseñoSRS', 'Gratuita', 'Documento de Visión - Toga Virtual (licencias gratuitas).docx')
os.makedirs(os.path.dirname(out), exist_ok=True)
print(d.guardar(out))
