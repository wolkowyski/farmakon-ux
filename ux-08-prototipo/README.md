# Semana 6 · UX-08 Prototipo navegable

## Qué pedía

Conectar las pantallas de alta fidelidad en un prototipo de Figma que se pueda recorrer: el flujo principal de punta a punta, el primer uso y un camino de recuperación. Cada recorrido tiene que tener un punto de inicio con nombre, al menos una interacción avanzada (una ventana superpuesta, Smart Animate o un cambio de estado) y estar probado en el tipo de dispositivo para el que se diseñó.

**Cómo se evaluaba:** el flujo principal se completa sin callejones sin salida; los puntos de inicio tienen nombre y coinciden con los flujos de UX-03; al menos una interacción avanzada funciona; el link del prototipo abre para alguien que no es del equipo.

## Qué hice

![Las pantallas y las hojas del prototipo, ordenadas por flujo](img/conexiones.png)

El prototipo está en la sección *Prototype · UX-08*, página 2 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-190). Se prueba desde el [link del prototipo](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1), que abre con el panel de flujos a la izquierda.

- **3 recorridos con el nombre de los flujos de UX-03:**
  - *Flujo 1 · Escanear la caja y entender la dosis:* Inicio, cámara, la ficha "¿Es este remedio?" (primero cargando y después para revisar y elegir para quién es), Guardar, el Inicio con el remedio nuevo marcado, índice con "¿Puedo tomarlo?" y las 5 preguntas, respuesta, siguiente pregunta, párrafo citado y preguntar hablando. "No es este" ofrece volver a escanear o buscar por nombre, y "Solo ver, sin guardar" va directo al índice.
  - *Flujo 2 · Primer uso:* bienvenida, aviso, letra y voz, para quién es y permiso de cámara, hasta el Inicio sin remedios (1.1a), con los tres pasos para empezar.
  - *Flujo 3 · Cuando algo sale mal:* sin conexión se abre el remedio guardado, con escanear y preguntar apagados en todas las pantallas. Desde el párrafo citado, "Avisar que se leyó mal" cambia la respuesta por su párrafo del prospecto. Hablar dos veces seguidas lleva a "No te entendí".
- **71 marcos:** 54 pantallas y 17 hojas, con los flujos 4 y 5 que se sumaron en UX-12 (la caja sin código y el nombre que no aparece), el párrafo citado de los efectos (1.21), "¿Puedo tomarlo?" con su párrafo (1.22 y 1.23), "Tomé de más" con el suyo (1.24 y 1.25), la hoja que se ve mientras lee en voz alta, las de elegir el remedio, las pantallas que faltaban y las de la revisión final (están abajo). Son 364 conexiones y ninguna pantalla queda sin salida.
- **Al día con la pasada de control:** el guardado era una hoja que se abría al volver del índice. Ahora sigue el flujo de la Extra 6, y el Inicio recién guardado pasa al estado sin halo con Smart Animate, así el remedio late una vez. En la app late dos: es un límite del prototipo.
- **Respuestas corregidas contra el prospecto:** al comparar cada respuesta con el texto de ANMAT aparecieron advertencias que se habían perdido al acortarlas. La dosis ahora avisa a los mayores de 65 y dice el máximo en comprimidos; "¿Con qué no lo mezclo?" nombra los anticoagulantes; "¿Qué efectos vigilar?", las señales de alergia, y "¿Cuándo consulto al médico?", las cuatro señales de guardia y los 2 o 3 días. Las citas muestran las oraciones completas y se deslizan.
- **"¿Puedo tomarlo?" (1.22):** el prospecto tiene una sección de personas que no pueden recibir este remedio y la app no la mostraba. Ahora es la primera fila del índice, arriba de la dosis, y responde con una lista para revisar de a un punto. No cuenta en el "1 de 5". Se eligió la lista sobre una sola frase, que dejaba afuera la coagulación y el embarazo, y sobre dos tarjetas, que escondían parte abajo.
- **Volver al Inicio:** desde el índice, "Inicio" volvía a la última respuesta leída, y desde la ficha, "Escanear" volvía a la carga. Los dos daban vueltas en círculo. Ahora cada botón va a la pantalla que nombra.
- **La pantalla de respuesta, revisada:** cuatro cambios elegidos entre variantes, que quedaron en la página Hand-off, sección [Auditoría · Variantes para elegir](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=138-7451).
  - *Escuchar* lleva la palabra, no solo el ícono, y comparte la fila con *Prospecto*. Abre "Leyendo la respuesta", con pausa y Cerrar. Se descartó un botón ancho debajo de la tarjeta porque no dejaba lugar para el aviso del médico.
  - "Lo que te dijo tu médico va primero." está debajo de cada respuesta. Entra porque se sacó el rótulo "Lo esencial del ibuprofeno", que repetía el botón de volver.
  - Cuando el prospecto no dice algo, la tarjeta lo avisa arriba, en rojo y con ícono: "No está en el prospecto". Antes el olvido y el sueño se veían como cualquier respuesta.
  - En la cita, la frase que respalda la respuesta va en negrita y subrayada en ámbar, y "Hay más abajo" avisa que el texto sigue.
- **Tomé de más (1.24):** el prospecto tiene una sección de sobredosis y la app no la mostraba. Es un botón rojo arriba del índice, siempre a la vista, y abre una pantalla con una sola acción: llamar al Centro Nacional de Intoxicaciones. El 0800 no está en el prospecto, que trae los teléfonos comunes de tres centros: sale de la [página del Ministerio de Salud](https://www.argentina.gob.ar/node/203034) y hay que confirmarlo antes de publicar la app. En el prototipo no llama.
- **Sobre qué remedio se pregunta:** desde el Inicio, la app daba por hecho que era Ibupirac. Ahora "¿Preguntaste esto?" muestra el remedio y se puede cambiar, y al escribir hay un "Cambiar de remedio". Se descartó elegirlo siempre primero, porque suma un paso.
- **La fecha del prospecto:** va debajo del nombre, en el índice. Si el prospecto cambia, la pregunta afectada lo avisa.
- **Los datos:** el aviso del primer uso dice que los remedios quedan guardados solo en el teléfono. Es una condición para programar la app, no solo un texto.
- **Pantallas que faltaban:** varios botones prometían pantallas que nadie había dibujado.
  - *Prospecto completo* (1.26): el texto de la ANMAT entero, con una lista arriba para saltar a cada sección. Las secciones van en otro orden que en el papel, con lo más importante primero. Se abre cuando el prospecto no responde una pregunta.
  - *Aviso completo* (2.6): qué hace la app y qué no, que puede equivocarse y qué pasa con los datos y con la voz.
  - *Ajustes* (4.1): letra, voz, las personas que cuidás y borrar todos los datos. Borrar es lo único que pide confirmación, porque no se puede deshacer.
  - *Agregar una persona* (4.2) y, en el primer uso, "Para otra persona" con cómo le decís (2.4b y 2.4c). Antes "Mamá" aparecía sin que nadie la cargara.
  - *El menú de cada remedio:* tres puntos arriba a la derecha, con prospecto completo, escuchar lo esencial, cambiar para quién es y quitar. Quitar no pregunta antes: en el Inicio (1.1d) queda un aviso con "Deshacer". Se descartó poner los tres puntos en cada fila del Inicio, porque es fácil tocarlos queriendo abrir el remedio.
- **Elegir una opción apaga la otra:** en la ficha, en la dosis y en "¿Qué se leyó mal?" quedaban las dos marcadas.
- **"No te entendí":** las sugerencias y "Escribir la pregunta" llevan a su pantalla.
- **Guardar, revisado:** el Flujo 1 empezaba con el ibuprofeno ya guardado, así que guardar parecía no hacer nada. Ahora arranca con dos remedios de Mamá.
  - En la ficha nadie viene elegido y Guardar se prende al elegir (1.3b a 1.3d). Antes arrancaba en "Para mí", y quien cuida podía guardar como propio el remedio de otra persona.
  - "No es este" está en la tarjeta del remedio: la ficha preguntaba "¿Es este remedio?" y no se podía contestar que no.
  - El aviso verde va en el lugar de "Ver los 3 remedios" y al tocarlo abre el remedio. Antes tapaba de quién era el otro.
- **La dosis no se corta:** en Mis remedios, el nombre va arriba y la dosis abajo, con para quién es.
- **Dictar el nombre:** lo que se oyó vuelve al campo para revisarlo (1.18b). Si el nombre no aparece, la app ofrece los parecidos (1.20).
- **Sin conexión (3.1 y 3.2):** siguen a la vista los remedios de las dos personas. Escanear y preguntar se apagan y dicen que hace falta internet, y "Reintentar" prueba de nuevo. Se descartó guardar la pregunta para responderla después: una duda de salud no espera.
- **Linterna (1.2):** un botón con la palabra, debajo del recuadro.
- **El prototipo recuerda lo que se elige (revisión final):** cada pantalla era una foto fija y, según el camino, se contradecían. Ahora los datos salen de variables de Figma, en la colección *Estado del prototipo*.
  - El remedio queda guardado para quien se eligió, y lo dicen el Inicio, la lista, el menú y Ajustes. Antes quedaba siempre "Para mí".
  - Con "Solo ver, sin guardar" no aparece en Mis remedios, y su menú ofrece guardarlo en vez de quitarlo.
  - Sin internet, la barra para preguntar también se apaga en las respuestas, y "Inicio" vuelve al Inicio sin conexión.
  - En el primer uso, si la persona no cuida a nadie, la ficha no pregunta para quién es.
  - "Avisar que se leyó mal" muestra el párrafo de esa respuesta. Antes mostraba siempre el de la dosis.
  - Al preguntar desde el Inicio, el botón de volver dice "Inicio" y vuelve ahí. Si el remedio todavía no está guardado, la pregunta lo nombra.
- **Pantallas nuevas de la revisión final:** el Inicio de la primera vez (1.1a), la lista completa que abre "Ver los 3 remedios" (1.27), los remedios de una persona desde Ajustes (4.3), quitar sin conexión (3.1b) y el campo de búsqueda vacío, con Buscar apagado (1.18).
- **Los últimos pendientes:** en Ajustes (4.1) se puede ver siempre el párrafo del prospecto y apagar la voz, y el prototipo lo respeta en las respuestas y en la barra para preguntar. Al terminar de escuchar, la hoja pregunta "¿Te sirvió?". Y A− y A+ se ven apagados al llegar al más chico y al más grande.
- **Un solo prospecto cargado:** los otros remedios abren una hoja que lo aclara. Es una nota del prototipo, no una pantalla de la app.

![La ficha sin nadie elegido, ya elegida y el Inicio con el remedio recién guardado](img/guardado.png)

- **Interacciones avanzadas:** las hojas de voz y "¿Qué se leyó mal?" se abren como ventanas superpuestas sobre la pantalla, y se cierran tocando afuera o con Cancelar. El paso de "Te escucho…" a "¿Preguntaste esto?" usa Smart Animate, y la cámara y la carga avanzan solas: la cámara a los 4 segundos, para dar tiempo a tocar "¿La caja no tiene código?", y la carga a los 2.
- **Prueba:** recorrí los tres flujos en el modo presentación, con el dispositivo configurado como iPhone 14 (390 × 844, el tamaño de las pantallas). Faltaba la vuelta atrás en "Abriendo el prospecto" y se agregó. En la revisión, la barra de progreso no dejaba ver en cuál de las 5 preguntas se estaba: ahora la actual es más larga y va en ámbar con borde de tinta, y el componente suma los pasos 2 y 4. El archivo está compartido como "cualquier persona con el link puede ver".

## Decisiones

- **Hojas como pantallas completas transparentes:** en el plan gratis, la API de Figma no deja elegir dónde aparece una superposición. Cada hoja es un marco del tamaño del teléfono con un velo y la hoja abajo, así se ve igual que en el diseño.
- **Simular lo que no se puede tocar:** la cámara y la carga avanzan solas porque en un prototipo no se puede escanear de verdad.
- **Solo dos respuestas armadas, al entregar:** dosis y "si me olvido una toma". La prueba de UX-09 mostró que las otras 3 hacían falta y se armaron ahí.

## Claves de la tarea

- Recorrerlo de punta a punta encontró una pantalla sin salida que en el archivo no se notaba.
- Los nombres de los recorridos son los de UX-03, así quien revisa compara el diagrama con lo que toca.
- El prototipo queda listo para la prueba con personas de UX-09.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con el link del prototipo (panel de flujos abierto) y el de esta carpeta.
