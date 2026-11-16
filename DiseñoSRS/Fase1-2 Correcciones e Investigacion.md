# Fases 1 y 2: correcciones del Documento de Visión e investigación del flujo de valor

Proyecto: **Toga Virtual** (Scriptify). Insumos revisados: `DVScriptify.pdf` (corrección de la profesora, nota 2,2/4), `ConsultaConLaProfe.txt`, el enunciado `SRSest.pdf`, las clases de la etapa de Análisis y el último `.docx` del Documento de Visión.

---

## 1. Diagnóstico central

La observación que pesa sobre todo el documento es una: **«no parece haber alcance real de automatización»**. En el flujo entregado el estudiante graba la pantalla de los lentes, pasa el video al computador y lo publica a mano en LinkedIn; en la consulta la profesora lo resumió así: si el estudiante tiene que ir a buscar y cargar todo, el recurso no aporta, y dos aplicaciones sueltas no son una solución. Además, en la Actividad 1 quien evalúa es el profesor, y ella pidió no contar con él.

Las demás correcciones (objetivos, limitaciones, factibilidad, CVDS) se derivan de esa.

## 2. Fase 1: matriz de correcciones

| # | Sección | Observación de la profesora | Corrección aplicada |
|---|---|---|---|
| 1 | Portada | «¿Título del proyecto?» | Título: **Toga Virtual**. Subtítulo: «Simulacros de juicio con IA y evidencia verificable». |
| 2 | Tabla de contenido | «Sólo se coloca la primera página» | Cada entrada lleva solo la página donde empieza (índice automático de Word). |
| 3 | Declaración de oportunidad | Al margen: «Estudiantes de cualquier universidad» | El mercado es el estudiante de último año de Derecho, sin una universidad ni un país como límite. La UCAB queda solo como sede del grupo piloto. |
| 4 | Declaración de oportunidad | Las ventajas de la solución «son parte de la Declaración de oportunidades» | Las cuatro ventajas pasan a la declaración como beneficios esperados. |
| 5 | Solución propuesta | «Quiten la delimitación de la UCAB» | Se quitó. |
| 6 | Solución propuesta | «¿Cómo recibe el estudiante la retroalimentación? ¿El recurso aporta feedback?» | Retroalimentación automática: el juez con IA de SimLab revisa cada pregunta, la admite o la rechaza con justificación, y al cierre la rúbrica se califica sola. Los compañeros coevalúan con una encuesta dentro del simulacro. |
| 7 | Solución propuesta | «SimLab exporta el simulacro a LinkedIn» era una afirmación sin sustento | Se eliminó, porque SimLab no tiene conexión con LinkedIn en ninguna edición (ver la Fase 2). El puente ahora es TalentLMS, que recibe los resultados por xAPI y emite el certificado que se comparte en LinkedIn con los campos ya llenos. |
| 8 | Objetivo general | «Lo resaltado no va. El objetivo es desarrollar una solución informática que apoye las actividades (lístenlas) del mercado» | Se reescribió como «Desarrollar una solución informática integrada que apoye… (1) ensayo de audiencias orales, (2) evaluación del desempeño y (3) certificación y proyección profesional». Sin universidad ni período. |
| 9 | Objetivos específicos 1–3 | «No es objetivo», «Es actividad, no objetivo», «No definieron objetivos, no aparece la evaluación» | Tres objetivos orientados a lo que hace el SI (automatizar el ensayo, la evaluación y la certificación) y uno de seguimiento del progreso. La evaluación tiene su propio objetivo. |
| 10 | Limitación 2 | «El piloto puede ser [UCAB], lo demás no» | Solo el grupo piloto se limita a la UCAB. |
| 11 | Limitación 4 | «Es parte del objetivo» | Se eliminó; la integración de soluciones comerciales queda dentro del objetivo general. |
| 12 | Limitación 6 | «Suena a que se desentienden del producto. ¿Cuál es el producto?» | Se eliminó. El producto es la solución integrada Toga Virtual: casos configurados, rúbrica, certificado y portal. |
| 13 | Limitación 7 | «[Usar solo Oculus Quest] no puede afectar el alcance» | Se eliminó. El simulacro corre en lentes, PC, Mac, tabletas y teléfonos. |
| 14 | Factibilidad Operacional Funcional | «¿Y el análisis de la factibilidad?» | Cada fila argumenta su valor según qué actividades cubre y qué se automatiza. |
| 15 | Factibilidad Operacional Política | «¿Análisis de la probabilidad de aceptación?» | Se analizan los factores de aceptación: costo cero para el estudiante, uso previo de LinkedIn, la barrera de la RV mitigada con PC o teléfono, y la escasez de estudiantes de último año. |
| 16 | Factibilidad Técnica TI | «Análisis de los recursos», «no se necesita conector» era falso | Se analizan los recursos: licencia, equipos, xAPI, API de IA y planes gratuitos. Sí hay integración: xAPI entre SimLab y TalentLMS, y «Agregar al perfil» en LinkedIn. |
| 17 | Factibilidad Técnica RRHH | «Por lo que han repetido no parece suficiente alcance» | Se justifica según el alcance real: un caso por área, el juez IA, la rúbrica y la integración xAPI. |
| 18 | Factibilidad Económica | «Son al revés» (pesos) y «¿Análisis de costos vs. retorno de inversión?» | Pesos corregidos: desarrollo 10 % y mantenimiento 20 %. Se añade el costo por estudiante y la comparación con una alternativa de mercado. |
| 19 | Marco de trabajo | «Si es una iteración no hay iteración» | Se quitó la «iteración única». El modelo pasa a ser lineal (cascada) con prototipo en Diseño Global. **El equipo debe confirmar este cambio de modelo.** |
| 20 | CVDS | «No va la iteración, simplemente es la etapa de Implementación», «Aplicado al proyecto…» | Etapas: Inicio, Análisis, Diseño Global e Implementación. Según la consulta, la Implementación incluye la puesta en producción y el lanzamiento con la biblioteca de casos. Se eliminó la Transición y sus 100 h pasan a Implementación. |
| 21 | Apéndice C (costos) | Sin análisis contra el retorno | Se añade el costo por estudiante y la comparación con alternativas. La licencia pasa a SimLab VR Studio **Ultimate educativa**, porque la Free no sirve (ver la Fase 2). |
| 22 | Apéndice D (actividades) | «El evaluador es el profesor. ¿Cuál es la automatización?» / «Parece que el estudiante debe cargar todo, ¿para qué sirve el recurso?» | Las actividades se documentan con diagramas de actividades UML y cada acción lleva su marca: **[A]** automatizada, **[S]** semiautomatizada o **[M]** manual. El profesor ya no participa. |
| 23 | Apéndice E (piloto) | «Eran al menos 4 usuarios potenciales; no justifican por qué, ni contacto, ni evidencias» | Tabla con 4 filas: nombre, semestre, contacto trazable, justificación y evidencia. **Faltan 2 usuarios: el equipo debe conseguirlos.** Además, el nombre de Santiago no coincide entre documentos («Ángel» en la entrevista, «Rangel» en el DV): hay que confirmarlo. |
| 24 | Referencias | Formato APA 7 incompleto | Estilo APA 7 (autor, año, título en cursiva, sitio, URL) con citas numeradas como las del DV original. |

Consejos de la consulta que también se incorporan:
- No limitar el mercado a una universidad ni a un país. Hay que pensar en lanzar la solución al mercado.
- La implementación incluye lanzar el producto con un catálogo de casos ya construidos de distintas áreas (penal, civil, mercantil, laboral).
- Si la propia aplicación genera recomendaciones, no hace falta el profesor. Por eso se añade el requisito de recomendar el siguiente caso a partir de los puntajes más bajos.
- La solución debe unir las dos aplicaciones con algo en medio que las justifique, en lugar de recomendar dos aplicaciones sueltas.

## 3. Fase 2: investigación (firecrawl y Playwright, 15/11/2026)

### 3.1 ¿SimLab con licencia gratuita exporta los simulacros? ¿Se conecta con LinkedIn?

**No en los dos casos.** Evidencia tomada con Playwright de la tabla de ediciones de la página de precios de SimLab, leyendo los íconos de cada columna:

| Función | Free | Pro ($499/año) | Ultimate ($999/año) |
|---|:---:|:---:|:---:|
| Crear escenas, cuestionarios, encuestas, medición de usuario | ✔ | ✔ | ✔ |
| Exportar | ✘ | ✔ | ✔ |
| Integración LMS (xAPI / SCORM) | ✘ | ✔ | ✔ |
| Quitar marca de agua | ✘ | ✔ | ✔ |
| Soporte de IA (agentes con OpenAI / Gemini / OpenRouter) | ✘ | ✘ | ✔ |
| Web sockets | ✘ | ✘ | ✔ |
| Colaboración multiusuario | ✘ | ✘ | ✔ |

- Con la Free no hay exportación, ni IA, ni multiusuario, ni xAPI. La escena además lleva marca de agua permanente, y una escena guardada en Free no se abre en Pro.
- En ninguna edición hay conexión con LinkedIn. La documentación de *VR Evaluation* indica que los resultados van al LRS de SimLab (consultables en SimLab Admin) o se exportan como paquete **xAPI/SCORM** a un LMS. SimLab tiene un tutorial oficial con **TalentLMS**.
- Hay licencia educativa con 50 % de descuento para estudiantes y docentes: Ultimate a **$499,50/año**.

**Conclusión: el Caso 1 se descarta.** No existe conexión directa entre SimLab y LinkedIn, y la licencia gratuita no permite sacar los resultados del simulador.

### 3.2 Caso 2: aplicación puente

LinkedIn ofrece gratis, sin proceso de aprobación, el botón **«Agregar al perfil»**: cualquier emisor con página en LinkedIn puede abrir el formulario «Licencias y certificaciones» con nombre, emisor, fecha, ID y URL de verificación ya llenos. Ese es el puente real; LinkedIn no permite publicar en el perfil sin que el estudiante lo autorice. Las candidatas para emitir la credencial:

| Aplicación | ¿Recibe resultados de SimLab? | Evaluación sin profesor | Certificado → LinkedIn | Plan sin costo | Restricción por país |
|---|---|---|---|---|---|
| **TalentLMS** (recomendada) | Sí: xAPI, cmi5 y SCORM en todos los planes; tutorial oficial de SimLab | Puntaje del juez IA y coevaluación vía xAPI; pruebas y encuestas propias | Sí: «Compartir certificado en LinkedIn» con nombre, emisor, fecha y vencimiento autocompletados | Free: 5 usuarios y 10 cursos, sin vencimiento | Ninguna conocida; el plan Free no requiere tarjeta |
| Moodle (código abierto) | SCORM nativo; xAPI con complementos | Taller (*Workshop*): coevaluación entre pares con rúbrica | Insignias Open Badges, que se agregan a LinkedIn | Gratis, pero requiere servidor propio (hosting) | Ninguna, aunque el hosting y su mantenimiento suben el costo |
| Certifier | No (carga manual, CSV o automatizaciones) | No evalúa | Sí: «Add to LinkedIn» y verificación | Free: 250 credenciales/año | Ninguna conocida |
| Yoodli (IA de oratoria) | No | IA sobre la grabación: muletillas, ritmo | No | Free: 5 roleplays de por vida; Pro $8/mes | Ninguna conocida; evalúa *cómo* se dice más que *qué* se dice |
| LinkedIn (generalista del DV original) | No | No | Destino final, no emisor | Básico gratis | Disponible en Venezuela |

**Decisión:** solución de **dos aplicaciones**, como pide el proyecto (menor cantidad de proveedores):
1. **Especializada (Legal Tech con IA): SimLab VR Studio Ultimate, licencia educativa.** Sala multiusuario, juez, testigos y contraparte con IA, rúbrica con nodos *Report* y exportación xAPI.
2. **Generalista: TalentLMS.** Inscripción, historial, reportes de progreso, emisión automática del certificado y botón para compartirlo en LinkedIn.

LinkedIn deja de ser una aplicación que configura el equipo: queda como **entidad externa de destino**, porque es donde las firmas consultan el perfil.

Modelo de IA: **Gemini API**, cuyo nivel gratuito incluye los modelos Flash y está disponible en Venezuela. Se configura en SimLab con el nodo *Set AI Agent Model* (proveedor intercambiable: OpenAI, Gemini u OpenRouter).

### 3.3 Qué se automatiza (antes y después)

| Actividad | Antes (DV entregado) | Después (Toga Virtual) |
|---|---|---|
| Conseguir contraparte, testigos y juez | Manual: depende de compañeros y del profesor | **[A]** Los roles faltantes los cubren personajes con IA |
| Revisar preguntas y objeciones | Profesor | **[A]** El juez IA las admite o rechaza con justificación |
| Calificar la rúbrica | Profesor | **[A]** Nodos *Report* → puntaje por criterio (xAPI) |
| Coevaluación | No existía | **[S]** Encuesta de estrellas dentro del simulacro, que se registra sola |
| Registrar el resultado | El estudiante graba la pantalla y pasa el archivo | **[A]** El estado y el puntaje llegan a TalentLMS por xAPI |
| Emitir la evidencia | El estudiante redacta el proyecto en LinkedIn | **[A]** Certificado automático si el puntaje es ≥ 70/100 |
| Llevarla a LinkedIn | El estudiante llena todos los campos | **[S]** Un clic: LinkedIn abre el formulario ya lleno y el estudiante confirma |
| Seguir el progreso y recibir recomendaciones | No existía | **[A]** Reporte por criterio y recomendación del siguiente caso |

### 3.4 Demostración

`DiseñoSRS/Demo/puente-linkedin.html` simula el puente: toma los puntajes de un simulacro (juez IA más coevaluación), decide si aprueba, arma el certificado y genera el enlace oficial «Agregar al perfil» de LinkedIn con los campos precargados. Se abre en cualquier navegador, sin servidor.

### 3.5 Fuentes de la investigación
- SimLab Soft. VR Studio Pricing: https://www.simlab-soft.com/3d-products/vr-studio-buy.aspx
- SimLab Soft. VR Legal Training: https://www.simlab-soft.com/use_cases/simlab-vr-law-court.aspx
- SimLab Soft. VR Evaluation (Help): https://simlab-soft.com/help/books/simlab-vr-studio-help/chapter/vr-evaluation
- SimLab Soft. AI Agent nodes: https://help.simlab-soft.com/books/dynamic-training-builder-nodes-manual/page/ai-agent
- SimLab Soft. Personal educational license: https://www.simlab-soft.com/use_cases/education-sub/educational-license.aspx
- LinkedIn. Botón «Agregar al perfil»: https://www.linkedin.com/help/linkedin/answer/a528030
- TalentLMS. Pricing: https://www.talentlms.com/pricing
- TalentLMS. Compartir certificaciones en LinkedIn: https://help.talentlms.com/hc/en-us/articles/9651322415900
- Moodle Docs. Workshop activity: https://docs.moodle.org/en/Workshop_activity
- Certifier. Pricing: https://certifier.io/pricing
- Yoodli. Pricing: https://yoodli.ai/pricing
- Google. Gemini API pricing: https://aistudio.google.com/docs/pricing ; regiones: https://ai.google.dev/gemini-api/docs/available-regions

## 4. Pendientes que el equipo debe resolver

1. Conseguir **2 usuarios más** para el piloto (mínimo 4) con contacto trazable y una evidencia de aceptación (captura o correo).
2. Confirmar si el apellido de Santiago es Ángel o Rangel.
3. Confirmar las **fechas reales** de las actividades de la etapa de Análisis (Apéndice B del SRS). Las que se pusieron son las estimadas.
4. Validar en Diseño Global que el paquete xAPI de SimLab corre para los estudiantes con el visor gratuito de SimLab desde TalentLMS (prueba con una cuenta Free de TalentLMS).
5. Confirmar el cambio de modelo a cascada o mantener la entrega evolutiva justificándola sin iteraciones.
