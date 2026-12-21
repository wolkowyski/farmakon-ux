# Semana 6 · UX-08 Prototipo navegable

## Qué pedía

Conectar las pantallas de alta fidelidad en un prototipo de Figma que se pueda recorrer: el flujo principal de punta a punta, el primer uso y un camino de recuperación. Cada recorrido tiene que tener un punto de inicio con nombre, al menos una interacción avanzada (una ventana superpuesta, Smart Animate o un cambio de estado) y estar probado en el tipo de dispositivo para el que se diseñó.

**Cómo se evaluaba:** el flujo principal se completa sin callejones sin salida; los puntos de inicio tienen nombre y coinciden con los flujos de UX-03; al menos una interacción avanzada funciona; el link del prototipo abre para alguien que no es del equipo.

## Qué hice

![Las pantallas del prototipo con sus conexiones y los tres puntos de inicio](img/conexiones.png)

El prototipo está en la sección *Prototype · UX-08*, página 2 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-190). Se prueba desde el [link del prototipo](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1), que abre con el panel de flujos a la izquierda.

- **3 recorridos con el nombre de los flujos de UX-03:**
  - *Flujo 1 · Escanear la caja y entender la dosis:* Inicio, cámara, abriendo el prospecto, índice de 5 preguntas, respuesta, siguiente pregunta, párrafo citado y preguntar hablando. Volver del índice ofrece guardar el remedio.
  - *Flujo 2 · Primer uso:* bienvenida, aviso, letra y voz, para quién es y permiso de cámara, hasta el Inicio.
  - *Flujo 3 · Cuando algo sale mal:* sin conexión se abre el remedio guardado. Desde el párrafo citado, "Algo no está bien" cambia la respuesta por el texto del prospecto. Hablar dos veces seguidas lleva a "No te entendí".
- **21 marcos y 54 conexiones:** 15 pantallas y 6 hojas. Ninguna pantalla queda sin salida.
- **Interacciones avanzadas:** las hojas de voz, guardar y "Algo no está bien" se abren como ventanas superpuestas sobre la pantalla, y se cierran tocando afuera o con Cancelar. El paso de "Te escucho…" a "¿Preguntaste esto?" usa Smart Animate, y la cámara y la carga avanzan solas a los 2 segundos.
- **Prueba:** recorrí los tres flujos en el modo presentación, con el dispositivo configurado como iPhone 14 (390 × 844, el tamaño de las pantallas). Faltaba la vuelta atrás en "Abriendo el prospecto" y se agregó. En la revisión, la barra de progreso no dejaba ver en cuál de las 5 preguntas se estaba: ahora la actual es más larga y va en ámbar con borde de tinta, y el componente suma los pasos 2 y 4. El archivo está compartido como "cualquier persona con el link puede ver".

## Decisiones

- **Hojas como pantallas completas transparentes:** en el plan gratis, la API de Figma no deja elegir dónde aparece una superposición. Cada hoja es un marco del tamaño del teléfono con un velo y la hoja abajo, así se ve igual que en el diseño.
- **Simular lo que no se puede tocar:** la cámara y la carga avanzan solas porque en un prototipo no se puede escanear de verdad.
- **Solo dos respuestas armadas:** dosis y "si me olvido una toma". Las otras 3 preguntas vuelven al índice; armarlas no cambia la prueba de UX-09.

## Claves de la tarea

- Recorrerlo de punta a punta encontró una pantalla sin salida que en el archivo no se notaba.
- Los nombres de los recorridos son los de UX-03, así quien revisa compara el diagrama con lo que toca.
- El prototipo queda listo para la prueba con personas de UX-09.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con el link del prototipo (panel de flujos abierto) y el de esta carpeta.
