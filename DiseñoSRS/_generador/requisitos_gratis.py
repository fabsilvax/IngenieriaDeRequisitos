# -*- coding: utf-8 -*-
"""Requerimientos de Toga Virtual con licencias gratuitas. PIECES: P, I, Ec (economía), C, Ef (eficiencia), S."""

# (id, requerimiento, categorías PIECES, objetivo específico, prioridad, origen)
RF = [
    ('RF01', 'Registrar al estudiante en el portal con nombre, correo, universidad, país, semestre y área de interés.', {'I'}, 'OE1', 'Alta', 'G111'),
    ('RF02', 'Gestionar el catálogo de casos por área (penal, civil, mercantil y laboral): cada caso es un curso con expediente, '
             'guion de roles, enlace a la escena de SimLab, prueba de fundamentos y encuesta de coevaluación.', {'I'}, 'OE1', 'Alta', 'G112'),
    ('RF03', 'Inscribir al estudiante en un caso y asignarle un rol (litigante, juez o contraparte) con rotación entre simulacros.',
     {'I'}, 'OE1', 'Alta', '1.1'),
    ('RF04', 'Entregar a cada participante el expediente, el guion de su rol y el enlace de la sala de tres participantes.',
     {'I', 'Ec'}, 'OE1', 'Alta', '1.2, 1.3'),
    ('RF05', 'Guiar la audiencia por fases (apertura, interrogatorio, contrainterrogatorio y objeciones, cierre) con indicaciones '
             'y tiempo por fase dentro de la escena.', {'I'}, 'OE1', 'Alta', '1.4–1.8'),
    ('RF06', 'Registrar en el curso del caso el enlace de la grabación del simulacro.', {'I'}, 'OE1', 'Alta', '1.9'),
    ('RF07', 'Generar con IA, a partir de la grabación y de la rúbrica preparada, el puntaje por criterio, las fortalezas, los '
             'errores y el criterio a reforzar.', {'I', 'Ec'}, 'OE2', 'Alta', '2.1, 2.2'),
    ('RF08', 'Registrar la coevaluación del juez y de la contraparte mediante una encuesta con los criterios de la rúbrica.',
     {'I'}, 'OE2', 'Media', '2.3, 2.4'),
    ('RF09', 'Calificar automáticamente la prueba de fundamentos jurídicos del caso y mostrar el resultado al instante.',
     {'I', 'Ec'}, 'OE2', 'Alta', '2.6, 2.7'),
    ('RF10', 'Registrar en el historial del estudiante el resultado de cada caso: área, rol, fecha, estado y puntaje de la prueba.',
     {'I'}, 'OE2', 'Alta', '2.8'),
    ('RF11', 'Emitir automáticamente el certificado cuando el caso está completo (grabación registrada, coevaluación recibida y '
             'prueba con 70/100 o más) y enviarlo por correo.', {'I', 'Ec'}, 'OE3', 'Alta', '3.1, 3.2'),
    ('RF12', 'Abrir el formulario «Licencias y certificaciones» de LinkedIn con los datos del certificado precargados al pulsar '
             '«Compartir en LinkedIn».', {'I', 'Ec'}, 'OE3', 'Alta', '3.3, 3.4'),
    ('RF13', 'Generar el reporte de progreso por estudiante y por caso.', {'I', 'Ec'}, 'OE4', 'Media', '2.5, G33'),
    ('RF14', 'Calcular los indicadores de la solución: casos completados por estudiante, tasa de aprobación de la prueba, mejora '
             'entre el primer y el último simulacro, certificados compartidos y tiempo entre el cierre y el certificado.',
     {'Ec'}, 'OE4', 'Media', 'G33'),
    ('RF15', 'Enviar notificaciones: nuevo caso disponible, recordatorio semanal de práctica y certificado emitido.',
     {'I'}, 'OE3', 'Baja', 'P1, 3.2'),
]

RNF = [
    ('RNF01', 'La retroalimentación de la IA está disponible 10 min o menos después de enviar la grabación.', {'P'}),
    ('RNF02', 'La prueba se califica y su resultado se muestra en 5 s o menos.', {'P'}),
    ('RNF03', 'El certificado se emite 5 min o menos después de aprobarse la prueba.', {'P'}),
    ('RNF04', 'La sala de audiencia carga en 30 s o menos con una conexión de 10 Mbps.', {'P'}),
    ('RNF05', 'Roles de acceso al portal: Administrador (configura casos, usuarios y plantilla del certificado) y Estudiante '
              '(practica, consulta y comparte).', {'C'}),
    ('RNF06', 'Toda sesión del portal exige autenticación con correo y contraseña.', {'C'}),
    ('RNF07', 'La credencial solo llega al perfil de LinkedIn cuando el estudiante inicia sesión y confirma el formulario.', {'C'}),
    ('RNF08', 'La grabación solo se envía a la IA con el consentimiento de los tres participantes.', {'C'}),
    ('RNF09', 'Los casos son ficticios o anonimizados y no incluyen datos personales de los participantes.', {'C'}),
    ('RNF10', 'El simulacro se ejecuta en Meta Quest 2 y 3, PC con Windows, Mac, Android e iOS.', {'Ef'}),
    ('RNF11', 'Cada sala admite como máximo 3 participantes, el límite de la colaboración gratuita de SimLab.', {'Ef'}),
    ('RNF12', 'Durante el piloto el portal opera con 5 usuarios (4 estudiantes y 1 administrador) y hasta 10 cursos (casos), '
              'los límites del plan gratuito de TalentLMS.', {'Ef'}),
    ('RNF13', 'La grabación enviada a la IA dura 45 min o menos, para respetar los límites del nivel gratuito.', {'Ef'}),
    ('RNF14', 'Los datos del certificado se entregan a LinkedIn con los parámetros del botón «Agregar al perfil»: nombre, emisor, '
              'fecha, identificador y URL de verificación.', {'Ef'}),
    ('RNF15', 'La interfaz, los casos, la rúbrica y los mensajes están en español.', {'S'}),
    ('RNF16', 'Se entrega una guía de uso y un video tutorial de 5 min para el estudiante.', {'S'}),
    ('RNF17', 'El certificado usa una plantilla con la identidad visual de Toga Virtual.', {'S'}),
    ('RNF18', 'Los reportes del portal se exportan y respaldan una vez al mes.', {'S'}),
    ('RNF19', 'Se presta soporte técnico de 2 h al mes para incidencias y ajustes.', {'S'}),
    ('RNF20', 'Los casos, la prueba y la encuesta se crean y modifican sin programar, con los editores del portal y del simulador.', {'S'}),
    ('RNF21', 'El modelo de IA se cambia por otro sin rehacer los casos, porque la rúbrica y las instrucciones son un texto preparado.', {'S'}),
    ('RNF22', 'Si la IA no está disponible, el caso se completa con la coevaluación y la prueba, y la retroalimentación de la IA '
              'se envía después.', {'S'}),
]

ISO = [
    ('Funcionalidad', 'Seguridad', 'RNF05, RNF06, RNF07, RNF08, RNF09', 'Control de acceso, consentimiento para publicar y compartir y protección de datos.'),
    ('Funcionalidad', 'Interoperabilidad', 'RNF14', 'Entrega de los datos del certificado a LinkedIn con el formato de su botón.'),
    ('Fiabilidad', 'Tolerancia a fallos', 'RNF22', 'El caso se completa aunque la IA no esté disponible.'),
    ('Fiabilidad', 'Recuperabilidad', 'RNF18', 'Respaldo mensual de los reportes.'),
    ('Usabilidad', 'Comprensibilidad', 'RNF15', 'Todo el contenido en español.'),
    ('Usabilidad', 'Facilidad de aprendizaje', 'RNF16', 'Guía de uso y video tutorial.'),
    ('Usabilidad', 'Atractivo', 'RNF17', 'Certificado con identidad visual propia.'),
    ('Eficiencia', 'Comportamiento temporal', 'RNF01, RNF02, RNF03, RNF04', 'Tiempos máximos de respuesta.'),
    ('Eficiencia', 'Utilización de recursos', 'RNF11, RNF12, RNF13', 'Capacidad por sala y límites de los planes gratuitos.'),
    ('Mantenibilidad', 'Cambiabilidad', 'RNF20', 'Casos, prueba y encuesta editables sin programar.'),
    ('Mantenibilidad', 'Analizabilidad', 'RNF19', 'Soporte técnico mensual para diagnosticar incidencias.'),
    ('Portabilidad', 'Adaptabilidad', 'RNF10', 'Ejecución en lentes, PC, Mac y teléfonos.'),
    ('Portabilidad', 'Reemplazabilidad', 'RNF21', 'Modelo de IA intercambiable.'),
]
