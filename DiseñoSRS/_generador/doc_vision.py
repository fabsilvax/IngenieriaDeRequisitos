# -*- coding: utf-8 -*-
"""Documento de Visión corregido de Toga Virtual. Uso: python -I doc_vision.py"""
import os
from estilo import Doc, RAIZ
from referencias import REF

d = Doc('Toga Virtual', 'Documento de Visión — versión corregida', fecha='noviembre de 2026')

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
    'alegato o un interrogatorio hacen falta compañeros que hagan de contraparte y testigos, y un profesor que haga de juez; '
    'reunirlos en la agenda de último año, que se reparte entre clases, oficina y trabajo de calle, es difícil {{entrevista}}.',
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
    'comerciales, un flujo de valor que permita al estudiante ensayar audiencias con un juez, testigos y contraparte '
    'manejados por inteligencia artificial (IA) cuando no tiene con quién practicar, recibir una evaluación inmediata sin '
    'esperar a un docente y convertir cada simulacro aprobado en una credencial verificable en LinkedIn, donde la consultan '
    'quienes ofrecen pasantías {{legaltech,aulacm}}. Los beneficios esperados son cuatro:')
d.lista(['Práctica de litigio frecuente y sin riesgo, a cualquier hora y desde lentes de realidad virtual, PC o teléfono.',
         'Retroalimentación objetiva e inmediata, con rúbrica calificada por el juez con IA y coevaluación de compañeros.',
         'Evidencia verificable de competencias en el perfil profesional, emitida sin trámites manuales.',
         'Mayor visibilidad ante firmas de abogados, departamentos jurídicos y tribunales.'])

# ---------------------------------------------------------------- 2
d.titulo('Solución informática propuesta')
d.p('La solución, **Toga Virtual**, integra dos plataformas comerciales bajo un modelo de consultoría de Tecnologías de la '
    'Información {{legaltech}}: una aplicación especializada Legal Tech con IA, donde ocurre la práctica y la evaluación, y una '
    'aplicación generalista que administra al estudiante, emite la credencial y la lleva a LinkedIn.')
d.lista([
    '**Aplicación especializada: SimLab VR Studio Ultimate (licencia educativa).** Plataforma de SimLab Soft para crear sin '
    'programar salas de audiencia virtuales con hasta 30 participantes en lentes de realidad virtual, PC, Mac, tabletas y '
    'teléfonos {{simlab_court}}. Sus agentes de IA, conectados a modelos de OpenAI o Gemini, actúan como juez, testigos o '
    'contraparte: el juez revisa cada pregunta, rechaza las improcedentes con una justificación y entrega una evaluación '
    'estructurada {{simlab_court,simlab_ia}}. Los resultados de cada criterio de la rúbrica se reportan con nodos *Report* y se '
    'exportan por el estándar xAPI a cualquier sistema de gestión del aprendizaje {{simlab_eval}}. Se elige la edición '
    'Ultimate porque la Free no exporta, no integra IA ni permite varios usuarios {{simlab_precio}}.',
    '**Aplicación generalista: TalentLMS.** Sistema de gestión del aprendizaje en la nube cuyo plan gratuito admite cinco '
    'usuarios, diez cursos y paquetes xAPI {{talent_precio}}. Registra al estudiante, recibe el puntaje de cada simulacro, '
    'emite el certificado al aprobarlo y ofrece el botón «Compartir en LinkedIn», que abre el formulario de licencias y '
    'certificaciones con el nombre, el emisor y la fecha ya cargados {{talent_linkedin}}.',
])
d.p('LinkedIn no se configura como tercera aplicación: es el entorno donde el estudiante ya tiene su perfil y donde las '
    'organizaciones lo consultan. El botón «Agregar al perfil» es gratuito y no requiere aprobación {{linkedin_boton}}.')
d.p('En el flujo de valor (Figura 1) el estudiante se inscribe y elige un caso y un rol en TalentLMS; ensaya la audiencia en '
    'SimLab con compañeros o con personajes de IA; el juez con IA califica la rúbrica y los compañeros coevalúan; el '
    'resultado viaja por xAPI a TalentLMS, que emite el certificado si el puntaje alcanza 70 de 100 y recomienda el siguiente '
    'caso; por último, el estudiante confirma en LinkedIn la credencial precargada. Las marcas [A], [S] y [M] indican qué hace '
    'el sistema y qué hace la persona; en ningún paso interviene un profesor.')
d.figura('Figura 1 - Flujo de valor', 'Flujo de valor de Toga Virtual.')

# ---------------------------------------------------------------- 3
d.titulo('Objetivos')
d.sub('Objetivo general')
d.p('Desarrollar una solución informática integrada, conformada por una aplicación Legal Tech de simulación de juicios con IA '
    'y una plataforma generalista de gestión del aprendizaje, que apoye a los estudiantes de último año de Derecho en tres '
    'actividades: el ensayo de audiencias orales, la evaluación de su desempeño y la certificación verificable de esa práctica '
    'ante quienes ofrecen pasantías.')
d.sub('Objetivos específicos')
objs = [
    ('Automatizar la conformación y conducción de simulacros de audiencia oral con juez, testigos y contraparte manejados por IA.',
     'Salas multiusuario por área (penal, civil, mercantil y laboral); asignación de los roles faltantes a personajes con IA; '
     'conducción por fases (apertura, interrogatorio, objeciones y cierre); revisión en tiempo real de cada pregunta u objeción.'),
    ('Automatizar la evaluación del desempeño del estudiante sin intervención docente.',
     'Rúbrica de cinco criterios calificada por el juez con IA, coevaluación de los compañeros, consolidación del puntaje, '
     'retroalimentación inmediata y recomendación del siguiente caso según el criterio más débil.'),
    ('Automatizar la emisión de credenciales verificables por simulacro aprobado y su incorporación al perfil de LinkedIn.',
     'Envío del resultado por xAPI, certificado automático con caso, rol, puntaje y fecha, notificación por correo y formulario '
     'de LinkedIn precargado que el estudiante solo confirma.'),
    ('Proveer reportes de progreso e indicadores de uso de la solución.',
     'Historial por estudiante, evolución de puntajes entre el primer y el último simulacro, tasa de aprobación y número de '
     'credenciales compartidas, medidos en el grupo piloto.'),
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
    'Durante el piloto, el plan gratuito de TalentLMS limita la solución a cinco usuarios y diez cursos (casos) {{talent_precio}}.',
    'LinkedIn solo agrega la credencial al perfil con la autorización del estudiante, que confirma el formulario precargado '
    '{{linkedin_boton}}.',
    'La calidad de las respuestas del juez y de los testigos depende del modelo de IA disponible y de sus límites de uso '
    '{{gemini_precio}}.',
], numerada=True)

# ---------------------------------------------------------------- 4
d.titulo('Cuadro de factibilidad')
fact = [
    ('Operacional – Funcional\n20 %',
     'Cubre las tres actividades del objetivo general. SimLab automatiza la conducción del simulacro y la calificación con '
     'IA {{simlab_court}}; TalentLMS automatiza el registro, el certificado y su paso a LinkedIn {{talent_linkedin}}. Lo único '
     'manual es lo que debe hacer la persona: litigar, coevaluar y autorizar la publicación.', '5/5\n(5 × 0,20) = 1,00'),
    ('Operacional – Política\n20 %',
     'Probabilidad de aceptación alta: el estudiante ya usa LinkedIn y busca pasantías por contactos {{entrevista}}; la '
     'solución no le cuesta nada y elimina la espera de compañeros y profesores. Riesgos: la realidad virtual es nueva para la '
     'mayoría (se mitiga con PC y teléfono) y los estudiantes de último año son escasos y tienen poco tiempo {{entrevista}}.',
     '4/5\n(4 × 0,20) = 0,80'),
    ('Técnica – TI\n15 %',
     'Recursos disponibles: licencia educativa con 50 % de descuento {{simlab_edu}}, visor en los equipos que ya tienen los '
     'estudiantes, xAPI en el plan gratuito de TalentLMS {{talent_precio}} y nivel gratuito de Gemini disponible en Venezuela '
     '{{gemini_precio,gemini_region}}. Pendiente: validar en Diseño Global la ejecución del paquete xAPI desde TalentLMS.',
     '4/5\n(4 × 0,15) = 0,60'),
    ('Técnica – RRHH\n15 %',
     'El equipo de tres ingenieros cubre análisis, configuración y pruebas. El alcance real exige construir un caso por área, '
     'la rúbrica, el juez con IA y la integración xAPI; el equipo no ha usado antes el Training Builder, por lo que se reservan '
     'horas de aprendizaje en Implementación.', '4/5\n(4 × 0,15) = 0,60'),
    ('Económica – Desarrollo\n10 %',
     '$4.757,24 para 718 horas y la licencia del primer año (Apéndice C).', '4/5\n(4 × 0,10) = 0,40'),
    ('Económica – Mantenimiento anual\n20 %',
     '$641,82 al año. Con 40 estudiantes el costo es de $51,75 por estudiante al año, frente a $240 de un entrenador de '
     'oratoria con IA que no evalúa contenido jurídico {{yoodli}} (Apéndice C).', '4/5\n(4 × 0,20) = 0,80'),
    ('**Total estimado de factibilidad**', '', '**4,20/5**\n**84 %**'),
]
d.tabla(['Factibilidad', 'Análisis', 'Valor'], fact, [3.0, 9.6, 2.4], 'Cuadro de factibilidad del proyecto.', centrar=(2,), tam=8.5)

# ---------------------------------------------------------------- 5
d.titulo('Marco de trabajo')
d.p('Se adopta un **modelo lineal (cascada) con prototipo en Diseño Global** {{mcconnell,pressman,metodologias}}. Los '
    'requisitos se estabilizan en Análisis, porque no se programa sino que se configuran herramientas existentes cuyo '
    'alcance ya se conoce {{mcconnell}}. En Diseño Global se construye un prototipo con un caso completo y se valida con el '
    'grupo piloto antes de configurar el resto {{pressman}}. La Implementación es una sola etapa, sin iteraciones: incluye la '
    'configuración de la biblioteca de casos, las pruebas con el piloto y la puesta en producción, de modo que la solución '
    'sale al mercado con casos de distintas áreas ya listos.')
d.figura('Figura 2 - Esquema del CVDS', 'Esquema del CVDS de Toga Virtual.', ancho=13.5)
d.lista(['**Inicio:** oportunidad, solución, objetivos, factibilidad y planificación.',
         '**Análisis:** requerimientos clasificados con PIECES e ISO 9126, diagrama de contexto, procesos y evaluación formal '
         'de las aplicaciones.',
         '**Diseño Global:** arquitectura de la integración SimLab–TalentLMS–LinkedIn, diseño de casos y rúbricas, y prototipo '
         'validado.',
         '**Implementación:** configuración de cuatro casos por área, plantilla de certificado, pruebas con el grupo piloto, '
         'guía de uso y lanzamiento.'])

ref_ancla = d.marcador()

# ---------------------------------------------------------------- Apéndices
d.titulo('Apéndice A. Planificación general')
d.tabla(['Etapa', 'Inicio', 'Fin', 'Horas', 'Roles involucrados'],
        [('Inicio', '05/10/2026', '29/10/2026', '100', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Análisis', '30/10/2026', '26/11/2026', '108', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Diseño Global', '27/11/2026', '08/01/2027', '120', 'Analista, Arquitecto de Software, Desarrollador'),
         ('Implementación (incluye puesta en producción)', '11/01/2027', '04/06/2027', '390',
          'Analista, Arquitecto de Software, Desarrollador'),
         ('**Total**', '', '', '**718**', '')],
        [3.9, 2.4, 2.4, 1.6, 4.7], 'Planificación general por etapa.', prefijo='A1', centrar=(1, 2, 3))
d.figura('Figura A1 - Gantt general', 'Diagrama de Gantt de la planificación general.', prefijo='A1')

d.titulo('Apéndice B. Planificación detallada de la etapa de Inicio')
from diagramas import ACT_INICIO
rep = {25: 'A 10 h, AS 8 h, D 7 h', 9: 'A 3 h, AS 3 h, D 3 h', 14: 'A 7 h, AS 4 h, D 3 h', 12: 'A 3 h, AS 4 h, D 5 h',
       13: 'A 5 h, AS 4 h, D 4 h', 7: 'A 4 h, AS 1 h, D 2 h', 8: 'A 3 h, AS 3 h, D 2 h', 4: 'A 2 h, AS 1 h, D 1 h', 0: '—'}
filas = []
for k, (t, a, b, h) in enumerate(ACT_INICIO):
    r = rep[h] if not (h == 8 and k == 7) else 'A 3 h, AS 2 h, D 3 h'
    filas.append((t, a, b, f'{h} h', r))
d.tabla(['Actividad', 'Inicio', 'Fin', 'Horas', 'Horas por rol'], filas, [5.3, 2.4, 2.4, 1.6, 3.3],
        'Actividades de la etapa de Inicio (A: Analista, AS: Arquitecto de Software, D: Desarrollador).', prefijo='B1',
        centrar=(1, 2, 3))
d.figura('Figura B1 - Gantt Inicio', 'Diagrama de Gantt de la etapa de Inicio.', prefijo='B1')

d.titulo('Apéndice C. Desglose del costo total')
d.sub('Costo total de desarrollo')
d.tabla(['Rol o recurso', 'Horas', 'Costo por hora', 'Total (USD)'],
        [('Arquitecto de Software', '232', '$5,93 {{civ}}', '$1.375,76'),
         ('Analista', '234', '$5,93', '$1.387,62'),
         ('Desarrollador', '252', '$5,93', '$1.494,36'),
         ('SimLab VR Studio Ultimate, licencia educativa (primer año, 50 % de $999) {{simlab_precio,simlab_edu}}', '', '', '$499,50'),
         ('TalentLMS, plan Free {{talent_precio}}', '', '', '$0,00'),
         ('Gemini API, nivel gratuito {{gemini_precio}}', '', '', '$0,00'),
         ('**Total de desarrollo**', '**718**', '', '**$4.757,24**')],
        [7.0, 1.6, 2.6, 2.8], 'Costo total de desarrollo.', prefijo='C1', centrar=(1, 2, 3))
d.sub('Costo anual de mantenimiento')
d.tabla(['Recurso', 'Plan', 'Costo anual (USD)'],
        [('SimLab VR Studio', 'Ultimate educativa (renovación)', '$499,50'),
         ('TalentLMS', 'Free (hasta 5 usuarios)', '$0,00'),
         ('Gemini API', 'Nivel gratuito', '$0,00'),
         ('Soporte técnico', '2 h/mes × 12 meses × $5,93', '$142,32'),
         ('**Total anual**', '', '**$641,82**')],
        [5.0, 6.0, 3.5], 'Costo anual de mantenimiento.', prefijo='C2', centrar=(2,))
d.sub('Costo frente al retorno')
d.p('Al pasar del piloto al mercado, TalentLMS Core cuesta $1.428 al año para 40 usuarios {{talent_precio}}. El costo anual '
    'sería $499,50 + $1.428 + $142,32 = $2.069,82, es decir **$51,75 por estudiante al año**. Como referencia, un '
    'entrenador de oratoria con IA cuesta $240 al año por persona y no evalúa contenido jurídico {{yoodli}}; SimLab estima '
    'entre $200 y $500 por módulo de formación tradicional {{simlab_court}}. El retorno para el estudiante es tangible: la '
    'espera para conseguir con quién practicar pasa de días a minutos, la evaluación llega en menos de un minuto y publicar '
    'la evidencia pasa de 30–60 minutos de trabajo manual a menos de 5 minutos.')

d.titulo('Apéndice D. Documentación de las actividades de negocio')
d.p('Se modelan con diagramas de actividades UML {{uml}}. Cada acción lleva su identificador y una marca que indica qué se '
    'automatiza: **[A]** la realiza el sistema, **[S]** el sistema la prepara y la persona confirma, **[M]** la realiza la '
    'persona. Los carriles con «rol automatizado» representan funciones de negocio (juez, evaluador, emisor) que antes '
    'cumplía un profesor o el propio estudiante y que ahora asume la solución.')
d.sub('Actividad 1. Ensayar una audiencia oral (aplicación especializada)')
d.figura('Figura 5 - P1 Ensayar audiencia', 'Actividad 1: ensayar una audiencia oral.', ancho=13.5, prefijo='D1')
d.sub('Actividad 2. Evaluar el desempeño (aplicación especializada)')
d.figura('Figura 6 - P2 Evaluar desempeno', 'Actividad 2: evaluar el desempeño del simulacro.', ancho=13.5, prefijo='D2')
d.sub('Actividad 3. Certificar y proyectar el simulacro (aplicación generalista)')
d.figura('Figura 7 - P3 Certificar y proyectar', 'Actividad 3: certificar el simulacro y proyectarlo en LinkedIn.', ancho=13.5,
         prefijo='D3')

d.titulo('Apéndice E. Usuarios potenciales para el grupo piloto')
d.p('El piloto requiere al menos cuatro estudiantes de último año (séptimo a décimo semestre) que litiguen en sus prácticas '
    'o vayan a hacerlo, más una cuenta de administración; así se ajusta al plan gratuito de TalentLMS (cinco usuarios). Se '
    'eligen estudiantes que ya buscan pasantías y que participaron en el levantamiento de información {{entrevista}}.')
d.tabla(['Usuario', 'Semestre', 'Contacto trazable', 'Justificación', 'Evidencia'],
        [('Santiago Ángel', 'Último año', 'POR COMPLETAR (correo o LinkedIn)', 'Entrevistado el 16/10/2026; experiencia en pasantía corporativa.',
          'Captura de aceptación'),
         ('David Palacios', 'Último año', 'POR COMPLETAR (correo o LinkedIn)', 'Entrevistado el 16/10/2026; busca pasantía en firma.',
          'Captura de aceptación'),
         ('POR COMPLETAR', '', '', '', ''), ('POR COMPLETAR', '', '', '', '')],
        [2.8, 1.8, 3.4, 4.6, 2.4], 'Usuarios potenciales del grupo piloto.', prefijo='E1')
d.resaltar_pendiente('Pendiente del equipo: completar los contactos, conseguir dos usuarios más, adjuntar las capturas de '
                     'aceptación y confirmar el apellido de Santiago (Ángel o Rangel).')

d.titulo('Apéndice F. Cuadro comparativo de opciones para la aplicación generalista')
d.tabla(['Aplicación', 'Recibe resultados del simulador', 'Certificado y LinkedIn', 'Plan sin costo', 'Restricciones'],
        [('**TalentLMS** (elegida)', 'Sí, xAPI, cmi5 y SCORM en todos los planes {{talent_precio}}',
          'Certificado automático y «Compartir en LinkedIn» precargado {{talent_linkedin}}', '5 usuarios, 10 cursos',
          'Ninguna conocida'),
         ('Moodle', 'SCORM nativo; xAPI con complementos', 'Insignias Open Badges; coevaluación con Taller {{moodle}}',
          'Software libre', 'Requiere servidor propio'),
         ('Certifier', 'No; carga manual o automatizaciones', '«Add to LinkedIn» y verificación {{certifier}}',
          '250 credenciales/año', 'No evalúa'),
         ('LinkedIn', 'No', 'Es el destino, no el emisor {{aulacm}}', 'Básico', 'Ninguna en Venezuela')],
        [2.6, 3.4, 3.8, 2.4, 2.8], 'Opciones para la aplicación generalista.', prefijo='F1')

d.referencias(REF, ancla=ref_ancla)
out = os.path.join(RAIZ, 'DiseñoSRS', 'Documento de Visión - Toga Virtual (corregido).docx')
print(d.guardar(out))
