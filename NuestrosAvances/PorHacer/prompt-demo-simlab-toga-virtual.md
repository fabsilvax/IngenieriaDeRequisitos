Actúa como mi asistente técnico. Estoy en mi PC con Windows, con SimLab VR Studio (edición gratuita) y SimLab VR Viewer instalados. El SRS está en "C:\Users\User\Downloads\Scriptify - SRS - Toga Virtual.pdf"; léelo para respetar los nombres y requisitos. Mañana probamos una demo en un Meta Quest y necesito todo listo hoy, rápido.

## Contexto
- Proyecto: Toga Virtual (empresa Scriptify), simulador de audiencias orales para estudiantes de Derecho.
- Aplicaciones del SRS: SimLab VR Studio (sala con IA: juez, fiscal y testigos), SimLab VR Viewer en Meta Quest, Moodle + xAPI (notas y credencial con QR).
- No tengo licencia Pro ni VR Collaboration. La demo es de UN usuario y SIMULA lo prometido: personajes estáticos con audios pregrabados, carteles por fase y panel de resultados con KPIs de ejemplo.

## Qué debes generar (en C:\Users\User\Documents\TogaVirtualDemo\)
1. `caso.md`: un caso penal corto (robo simple, 1 acusado, 1 testigo), con rol del estudiante = Defensa. Incluye los hechos (5 líneas), el guion de 5 minutos por fase (Apertura, Interrogatorio, Objeción, Cierre) y lo que debe decir el estudiante en cada fase.
2. Audios WAV en `audios\`, generados con la voz en español de Windows (PowerShell + System.Speech; si no hay voz en español, avísame y usa la que exista):
   - `01_juez_apertura.wav`, `02_fiscal_apertura.wav`, `03_testigo_respuesta.wav`, `04_fiscal_objecion.wav`, `05_juez_decision.wav`, `06_juez_cierre.wav`. Cada audio dura 15 s o menos.
3. Carteles PNG de 1920x1080 en `carteles\` (Python con Pillow; instálalo si falta), con fondo azul oscuro y texto blanco grande:
   - `00_bienvenida.png`: "Toga Virtual · Caso: Robo simple · Rol: Defensa · Estudiante: [Nombre]"
   - `01_apertura.png`, `02_interrogatorio.png`, `03_objeciones.png`, `04_cierre.png`, cada uno con el nombre de la fase, una instrucción de 1 línea y el tiempo (por ejemplo "3:00 min").
   - `05_resultados.png`: KPIs Argumentación 80, Manejo de objeciones 70, Tiempos 90 → "Calificación 80/100 · APROBADO".
4. `xapi_ejemplo.json`: una sentencia xAPI válida (actor, verb "completed", object = caso, result con score.scaled 0.8 y los 3 KPIs como extensions, duration en formato ISO 8601), para mostrarla en pantalla (RF08).
5. `credencial.pdf`: credencial de aprobación con nombre, caso, fecha, nota 80/100, código único y un QR (librería qrcode) que apunte a https://ejemplo.moodle/verificar?codigo=ABC123 (RF11-RF12).
6. `pasos_simlab.md`: pasos cortos para armar la escena en SimLab VR Studio: importar la sala, colocar juez, fiscal, testigo y avatares de público estáticos, poner los carteles como imágenes/planos, asociar cada audio a un trigger por proximidad o clic, publicar la escena y abrirla en el Quest con SimLab VR Viewer. Avisa qué parte puede requerir Pro.
7. `guion_presentacion.md`: qué decir en 5 minutos, mapeando cada momento a su RF (RF03 a RF12) y aclarando que es un "prototipo de interacción en edición gratuita".

## Reglas
- Hazlo todo con scripts que ejecutes tú. Muéstrame solo el resultado final y la lista de archivos.
- Textos en español de Venezuela, formales y cortos.
- Si algo falla (voz, librería), usa una alternativa y dime en una línea qué cambiaste.
