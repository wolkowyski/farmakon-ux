# Semana 5 · UX-07 La superficie de IA

## Qué pedía

Diseñar a propósito la parte de la app donde trabaja la IA. Primero, elegir cómo se usa la IA (un chat, ayuda dentro de la pantalla o un agente que hace algo y lo muestra para revisar) y defender la elección frente a otra opción. Después, aplicar al menos 4 patrones con nombre de la biblioteca Shape of AI: al menos uno de control y uno de confianza. También mostrar qué ve la persona cuando la IA se equivoca, tarda o no está segura, y revisar el diseño contra 6 o más de las 18 pautas de Microsoft (HAX), con pasa o falla.

**Cómo se evaluaba:** la elección del modelo se discute contra al menos una alternativa; hay 4 patrones o más con su nombre, uno de control y uno de confianza; las fallas y las dudas tienen pantallas diseñadas, no un aviso de error; la auditoría cubre 6 pautas o más, con fallas honestas y cómo arreglarlas.

## Qué hice

![Índice, respuesta, párrafo citado y escucha, con los patrones marcados](img/pantallas-ia.png)

Todo está en la sección *UI · UX-06 y UX-07*, página 2 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=57-4576), en el cuadro *UX-07 · Superficie de IA*, debajo de las pantallas de UX-06. La exploración está arriba a la derecha de la misma sección, en los cuadros *UX-07 · …*.

- **Modelo de interacción:** respuestas guiadas. Al abrir un remedio se ve un índice con las 5 preguntas esenciales (cuánto y cada cuánto, si me olvido una toma, con qué no mezclarlo, qué efectos vigilar y cuándo consultar), con la dosis primera y destacada. Cada respuesta se lee de a una. La pregunta propia se puede hacer hablando o escribiendo, y solo busca en el prospecto de ese remedio. Después se sumó una fila arriba, "¿Puedo tomarlo?", con la lista de quiénes no pueden (está contada en [UX-08](../ux-08-prototipo/README.md)). Las pantallas de este cuadro y las dos imágenes están al día con esos cambios.
- **13 pantallas con los patrones rotulados:** 7 de uso normal (índice, respuesta, párrafo citado, escuchando, confirmar lo que oyó, respuesta a una pregunta propia y guardar) y 6 de falla.
- **9 patrones de Shape of AI:** Suggestions, Follow up, Open input, Citations, Verification, Controls, Disclosure, Caveat y Footprints. Hay tres de control (Citations, Verification y Controls) y tres de confianza (Disclosure, Caveat y Footprints). La tabla está en [patrones.md](patrones.md).
- **Fallas diseñadas:** tarda (ofrece leer el prospecto o cancelar), no entendió la voz (preguntas listas para tocar), no está en el prospecto (no adivina y dice dónde buscó), necesita un dato (pregunta para quién es si la dosis depende de la edad) y se equivocó (la persona lo marca y la respuesta se cambia por el párrafo tal cual).

![Tarda, no te entendí, no está en el prospecto y necesito un dato](img/fallas.png)

- **Auditoría HAX:** 11 pautas: 6 pasan, 1 a medias y 4 fallan, cada falla con su arreglo. Está en [hax.md](hax.md), con lo que se fue resolviendo después: ya no queda ninguna de las cinco sin arreglar.
- **Sistema extendido:** 6 componentes nuevos (botón de voz, botón redondo, bloque de pregunta, bloque de respuesta, fila de pregunta y barra para preguntar), documentados en el cuadro del sistema de UX-05, que pasa a tener 23. Los botones y la fila tienen estado de foco.
- **Revisión de calidad:** los colores de las 13 pantallas salen de variables (el único fijo es el contorno del teléfono, que no es parte de la app), todos los textos usan un estilo, el texto más bajo tiene 6,37:1 de contraste y todo lo que se toca mide 48 o más.

## Decisiones

- **Respuestas guiadas, no chat ni agente:** se dibujaron tres modelos. El chat libre (A) arranca en blanco y lleva a preguntas que el prospecto no responde. El agente con revisión (C) convertía "si hace falta" en avisos cada 6 horas, una decisión del médico; de él quedó solo el paso de revisión para guardar.
- **Menos cosas en pantalla y pregunta por voz:** la primera versión de las respuestas guiadas tenía demasiados elementos y no se distinguía la pregunta de la respuesta. Se probaron tres versiones (respuesta grande, bloques y una cosa por pantalla) y quedó la de bloques: la pregunta en ámbar suave, la respuesta con borde grueso y "Preguntar hablando" como botón principal, porque a muchas personas mayores les cuesta escribir.
- **Índice primero:** "1 de 5" no dejaba claro si se podía preguntar otra cosa. Se probaron tres formas (rótulo "Lo esencial", fila de temas e índice) y dos flujos. Quedó el índice al abrir el remedio, combinado con la respuesta de a una. Se aparta de UX-04, donde la dosis salía sin tocar nada: para no perderlo, la dosis es la primera del índice y va destacada. Se descartaron la fila de temas, porque hay que deslizarla, y abrir directo en la dosis.

## Claves de la tarea

- Las dos correcciones de la revisión cambiaron la pantalla principal: sacar elementos y separar pregunta de respuesta, y dejar claro que hay 5 respuestas listas y además se puede preguntar.
- La auditoría encontró 4 fallas que la pantalla no muestra: no dice que puede equivocarse, no explica qué pasa con la voz, no hay ajustes generales y no avisa si el prospecto cambia.
- Ninguna pantalla de falla es un aviso de error: cada una dice qué pasó y qué se puede hacer.

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link al cuadro *UX-07 · Superficie de IA* del Figma y a esta carpeta. La nota para los revisores resume el modelo elegido y sus alternativas, las vueltas de revisión, las 13 pantallas, los 9 patrones y la auditoría HAX.
