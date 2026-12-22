# Semana 4 · UX-04 Wireframes

## Qué pedía

Pasar los flujos de UX-03 a entre 10 y 15 pantallas en baja fidelidad: la tarea principal, el primer uso y al menos una recuperación. Además, generar al menos dos pantallas con IA dentro de Figma, dibujar las mismas a mano, comparar las dos versiones con 5 observaciones concretas y hacer dos rondas de revisión documentadas.

**Cómo se evaluaba:** las pantallas cubren los tres flujos y cada decisión se puede rastrear hasta UX-03; la comparación con la IA dice qué hizo bien, qué puso por defecto y qué se cambió; cada ronda de revisión muestra el comentario y el cambio que produjo.

## Qué hice

![Respuestas del remedio: una pregunta por vez, el párrafo citado y el audio](img/respuestas.png)

Todo está en la sección *Wireframes · UX-04*, página 1 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-184).

- **Lo que hizo la IA:** el agente de Figma armó Inicio y Respuestas del remedio con el prompt de [`ia/prompt-figma-agente.md`](ia/prompt-figma-agente.md). Quedaron arriba de todo. Lo único que cambió después es el texto del remedio: la versión entregada usaba un prospecto de España, y se pasó al de Ibupirac en la pasada de control.
- **IA contra a mano:** dos variantes a mano por pantalla, al lado de la copia de la IA, y 9 observaciones marcadas como "hizo bien", "puso por defecto" o "cambiamos".
- **Las 15 pantallas:** primer uso (5), tarea principal (7) y cuando algo sale mal (3). Cada una lleva la referencia a su flujo y su nota de UX-03, y una línea con el porqué.
- **Dos rondas de revisión:** con tres perfiles simulados (una persona mayor, una hija que cuida a su mamá y un revisor de accesibilidad). La ronda 1 dejó 5 cambios y la ronda 2, 3 más. Detalle en [`revision.md`](revision.md).
- **Revisión de calidad:** estados de carga, vacío, error, éxito y duda; todos los toques miden 48 o más; el texto pasa AA con un mínimo de 4,88:1.
- **Al día con lo que vino después:** en la pasada de control antes del capstone, la tarea principal sigue el flujo final. La hoja de guardar que aparecía al final (R5) pasó a ser la ficha "¿Es este remedio?", justo después de la carga (E2), con Guardar y "Solo ver, sin guardar". El Inicio ya no ofrece sacar una foto, la cámara dice "¿La caja no tiene código?" y X1 ofrece buscar por nombre. Las copias de la IA quedan con el diseño que propuso, porque son el registro de la comparación.

![Inicio, cámara, ficha cargando y ficha con Guardar](img/ficha.png)

## Decisiones

- **Inicio con escanear arriba:** el bloque grande de escanear llega hasta donde alcanza el pulgar y abajo quedan dos remedios y "Ver los 3". Se descartó "escanear abajo", con la lista arriba, porque sin remedios guardados la pantalla quedaba casi vacía.
- **Una pregunta por vez:** la respuesta se ve con la dosis primero, "1 de 5" y un salto directo a "¿Cuándo consultar al médico?". Se descartaron el acordeón de la IA, que dejaba cerradas 4 de las 5 respuestas, "la dosis primero", que mandaba las otras respuestas a otra pantalla, y "todo a la vista", que con letra grande obligaba a bajar mucho.
- **Bienvenida con la cápsula:** de tres variantes (nombre partido, nombre debajo del corte y cápsula), quedó la cápsula partida por ser la más simple y porque adelanta la idea del logo. Las otras dos quedan en el Figma como registro.

## Claves de la tarea

- La IA trajo contenido real y citas que coinciden con el prospecto, pero eligió un prospecto de España y escondió el audio y las respuestas; esas fueron las correcciones principales.
- Las dos rondas se hicieron con perfiles simulados, marcados así en el Figma. No reemplazan una prueba con personas reales, que llega en UX-09.
- Varios comentarios fueron de palabras y no de forma: "el código" sin decir cuál, o "la dosis la define tu médico" sin aclarar que el dato falta en el prospecto.

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link a la sección *Wireframes · UX-04* del Figma. La nota para los revisores aclara que los perfiles de las rondas son simulados.
