# -*- coding: utf-8 -*-
"""Requerimientos de Toga Virtual. PIECES: P, I, Ec (economía), C, Ef (eficiencia), S."""

# (id, requerimiento, categorías PIECES, objetivo específico, prioridad, origen)
RF = [
    ('RF01', 'Registrar al estudiante con nombre, correo, universidad, país, semestre y área de interés.', {'I'}, 'OE1', 'Alta', 'G111'),
    ('RF02', 'Gestionar el catálogo de casos por área (penal, civil, mercantil y laboral) con hechos, pruebas, roles, '
             'personalidad de los testigos y nivel de dificultad.', {'I'}, 'OE1', 'Alta', 'G112'),
    ('RF03', 'Permitir al estudiante elegir un caso y un rol (acusación o demandante, defensa o demandado) e iniciar el '
             'simulacro desde el portal.', {'I'}, 'OE1', 'Alta', '1.1'),
    ('RF04', 'Conformar la sala multiusuario y asignar automáticamente a personajes con IA los roles que no cubran '
             'compañeros (juez, testigos, contraparte).', {'I', 'Ec'}, 'OE1', 'Alta', '1.2, 1.3'),
    ('RF05', 'Conducir la audiencia por fases (apertura, interrogatorio, contrainterrogatorio, objeciones y cierre) con '
             'tiempo máximo por fase.', {'I'}, 'OE1', 'Alta', '1.4–1.11'),
    ('RF06', 'Revisar en tiempo real cada pregunta u objeción mediante el juez con IA, que la admite o la rechaza con una '
             'justificación.', {'I', 'Ec'}, 'OE1', 'Alta', '1.9'),
    ('RF07', 'Responder como testigo con IA según los hechos del caso y la personalidad configurada (hostil, nervioso, '
             'evasivo).', {'I'}, 'OE1', 'Media', '1.7'),
    ('RF08', 'Calificar automáticamente cada criterio de la rúbrica (estructura del alegato, fundamento legal, técnica de '
             'interrogatorio, manejo de objeciones y oratoria; 0 a 20 puntos cada uno).', {'I', 'Ec'}, 'OE2', 'Alta', '2.1'),
    ('RF09', 'Registrar la coevaluación de los compañeros con una encuesta de estrellas por criterio al cerrar la audiencia.',
     {'I'}, 'OE2', 'Media', '2.2'),
    ('RF10', 'Consolidar el puntaje final (70 % juez con IA y 30 % coevaluación) y generar la retroalimentación con '
             'fortalezas, errores y recomendaciones.', {'I', 'Ec'}, 'OE2', 'Alta', '2.3, 2.4'),
    ('RF11', 'Registrar en el historial del estudiante el resultado de cada simulacro: caso, área, rol, fecha, puntaje '
             'por criterio y estado (aprobado o no aprobado).', {'I'}, 'OE2', 'Alta', '2.5'),
    ('RF12', 'Emitir automáticamente el certificado de todo simulacro con puntaje igual o mayor a 70/100, con caso, área, '
             'rol, puntaje, fecha e identificador, y enviarlo por correo.', {'I', 'Ec'}, 'OE3', 'Alta', '3.1, 3.2'),
    ('RF13', 'Abrir el formulario «Licencias y certificaciones» de LinkedIn con los datos del certificado precargados al '
             'pulsar «Compartir en LinkedIn».', {'I', 'Ec'}, 'OE3', 'Alta', '3.3, 3.4'),
    ('RF14', 'Generar el reporte de progreso del estudiante con la evolución de cada criterio entre simulacros.',
     {'I', 'Ec'}, 'OE4', 'Media', '2.6, G33'),
    ('RF15', 'Recomendar el siguiente caso a partir del criterio con menor puntaje.', {'I', 'Ec'}, 'OE2', 'Media', '2.7'),
    ('RF16', 'Calcular los indicadores de la solución: simulacros por estudiante, tasa de aprobación, mejora entre el primer '
             'y el último simulacro, certificados compartidos y tiempo entre el cierre y el certificado.', {'Ec'}, 'OE4', 'Media', 'G33'),
    ('RF17', 'Enviar notificaciones: nuevo caso disponible, recordatorio semanal de práctica y certificado emitido.',
     {'I'}, 'OE3', 'Baja', 'P1, 3.2'),
]

RNF = [
    ('RNF01', 'El juez y los testigos con IA responden cada intervención en 3 s o menos en el 95 % de los casos.', {'P'}),
    ('RNF02', 'La calificación y la retroalimentación están disponibles 60 s o menos después del cierre de la audiencia.', {'P'}),
    ('RNF03', 'El certificado se emite 5 min o menos después de registrarse un resultado aprobado.', {'P'}),
    ('RNF04', 'La sala de audiencia carga en 30 s o menos con una conexión de 10 Mbps.', {'P'}),
    ('RNF05', 'Roles de acceso: Administrador (configura casos, usuarios, claves de IA y certificados) y Estudiante '
              '(practica, consulta y comparte).', {'C'}),
    ('RNF06', 'Toda sesión exige autenticación con correo y contraseña; la organización de SimLab solo admite usuarios '
              'invitados por el Administrador.', {'C'}),
    ('RNF07', 'La credencial solo llega al perfil de LinkedIn cuando el estudiante inicia sesión y confirma el formulario.', {'C'}),
    ('RNF08', 'Las claves de la API de IA se guardan en la cuenta de SimLab y nunca dentro del paquete distribuido.', {'C'}),
    ('RNF09', 'Los casos son ficticios o anonimizados y las instrucciones a la IA no incluyen datos personales del estudiante.', {'C'}),
    ('RNF10', 'El simulacro se ejecuta en Meta Quest 2 y 3, PC con Windows, Mac, Android e iOS.', {'Ef'}),
    ('RNF11', 'Cada sala admite hasta 30 participantes simultáneos.', {'Ef'}),
    ('RNF12', 'Los resultados se intercambian entre el simulador y el portal con el estándar xAPI (Tin Can) o cmi5.', {'Ef'}),
    ('RNF13', 'Cada simulacro tiene un límite de tokens de IA que mantiene el consumo dentro del nivel gratuito de Gemini '
              'durante el piloto.', {'Ef'}),
    ('RNF14', 'Durante el piloto la solución opera con 5 usuarios y hasta 10 cursos (casos) del plan gratuito de TalentLMS.', {'Ef'}),
    ('RNF15', 'La interfaz, los casos, la rúbrica y los mensajes están en español.', {'S'}),
    ('RNF16', 'Se entrega una guía de uso y un video tutorial de 5 min para el estudiante.', {'S'}),
    ('RNF17', 'El certificado usa una plantilla con la identidad visual de Toga Virtual.', {'S'}),
    ('RNF18', 'Los reportes de resultados se exportan y respaldan una vez al mes.', {'S'}),
    ('RNF19', 'Las respuestas de voz de la IA se muestran también como texto en pantalla.', {'S'}),
    ('RNF20', 'Se presta soporte técnico de 2 h al mes para incidencias y ajustes.', {'S'}),
    ('RNF21', 'Si el proveedor de IA no responde, el simulacro continúa con intervenciones guionizadas y registra el evento.', {'S'}),
    ('RNF22', 'Los casos y la rúbrica se crean y modifican sin programar, con el editor visual del simulador.', {'S'}),
    ('RNF23', 'El proveedor del modelo de IA (Gemini, OpenAI u OpenRouter) se cambia sin rehacer los casos.', {'S'}),
]

ISO = [
    ('Funcionalidad', 'Seguridad', 'RNF05, RNF06, RNF07, RNF08, RNF09', 'Control de acceso, consentimiento para publicar y '
     'protección de claves y datos.'),
    ('Funcionalidad', 'Interoperabilidad', 'RNF12', 'Intercambio de resultados por xAPI o cmi5 entre las dos aplicaciones.'),
    ('Fiabilidad', 'Tolerancia a fallos', 'RNF21', 'El simulacro continúa aunque falle el proveedor de IA.'),
    ('Fiabilidad', 'Recuperabilidad', 'RNF18', 'Respaldo mensual de los resultados.'),
    ('Usabilidad', 'Comprensibilidad', 'RNF15, RNF19', 'Español y texto en pantalla de las respuestas de voz.'),
    ('Usabilidad', 'Facilidad de aprendizaje', 'RNF16', 'Guía de uso y video tutorial.'),
    ('Usabilidad', 'Atractivo', 'RNF17', 'Certificado con identidad visual propia.'),
    ('Eficiencia', 'Comportamiento temporal', 'RNF01, RNF02, RNF03, RNF04', 'Tiempos máximos de respuesta.'),
    ('Eficiencia', 'Utilización de recursos', 'RNF11, RNF13, RNF14', 'Capacidad por sala y límites de los planes gratuitos.'),
    ('Mantenibilidad', 'Cambiabilidad', 'RNF22', 'Casos y rúbricas editables sin programar.'),
    ('Mantenibilidad', 'Analizabilidad', 'RNF20', 'Soporte técnico mensual para diagnosticar incidencias.'),
    ('Portabilidad', 'Adaptabilidad', 'RNF10', 'Ejecución en lentes, PC, Mac y teléfonos.'),
    ('Portabilidad', 'Reemplazabilidad', 'RNF23', 'Proveedor de IA intercambiable.'),
]
