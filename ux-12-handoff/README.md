# Semana 8 · UX-12 Entrega para desarrollo

## Qué pedía

Armar la página de hand-off para que alguien pueda programar la app sin preguntar: pantallas clave anotadas con medidas, comportamiento y casos borde, recursos exportados y un índice de componentes. Sin Dev Mode (plan gratuito), las anotaciones se hacen a mano con el mismo detalle. Además, una última revisión del prototipo y la entrega final con cuatro links: archivo de Figma, prototipo, caso de estudio y registro de horas del portal.

**Cómo se evaluaba:** las notas cubren comportamiento y casos borde, no solo medidas; los recursos están en el formato y la escala correctos; los cuatro links abren sin sesión donde se puede; el registro de horas está completo y coincide con las fechas de entrega.

## Qué hice

![Inicio y cámara anotados](img/pantallas-anotadas.png)

Todo está en la sección *Hand-off · UX-12* de la página Hand-off del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-192):

- **[Pantallas anotadas](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=77-13054):** 10 pantallas (Inicio, cámara, ficha del remedio, índice, respuesta de la dosis, párrafo citado, buscar por nombre, elegir la dosis y las dos hojas de voz). Cada número sobre la pantalla tiene su nota: medida con su token, qué hace y qué pasa en el caso borde.
- **[Estados y casos borde](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=77-13634):** carga, sin conexión, permiso de cámara, búsqueda sin resultado, error de campo, enviando, voz no entendida y reporte de lectura, más las reglas que valen para todas las pantallas (letra grande, movimiento reducido, foco, lector de pantalla, contraste). En la pasada de control se sumaron la ficha "¿Es este remedio?", el Inicio recién guardado, el error al guardar, la lista vacía, el prospecto no encontrado y el código que no es de un remedio.
- **[Índice de componentes](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=77-13910):** los 25 componentes con sus propiedades, cuántas veces se usan y en qué pantallas.
- **[Recursos exportados](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=77-14173):** están en [recursos](recursos/). 21 íconos en SVG con `currentColor` y en PNG a 1x, 2x y 3x; logotipo y símbolo en SVG y PNG a 1x, 2x y 3x, con una versión del símbolo para fondo oscuro; ícono de la app en 1024, 512, 192, 180 y 120. Cada pieza también tiene su configuración de exportación en Figma.
- **Pantalla nueva para cajas sin código:** "¿La caja no tiene código?" en la cámara llevaba a ninguna parte desde UX-10. Ahora abre *Buscar por nombre* (1.18), con micrófono dentro del campo para dictar, después *Elegir la dosis* (1.19) y un estado de error si el nombre no aparece (1.20). El campo sumó la propiedad "Con micrófono" en el sistema de diseño.
- **[Revisión final del prototipo](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=77-14276):** al entregar eran 34 pantallas y hojas, 118 conexiones y 5 flujos con nombre. Hoy son 71 y 364, con los mismos 5 flujos, ninguna pantalla sin salida y ningún link roto.

![Estados sumados en la pasada de control y en la auditoría](img/estados-nuevos.png)

- **Al día con la pasada de control:** el índice de componentes tenía los números de UX-12 y ahora cuenta las variantes de las extras (Botón 40, Campo 36, Tarjeta 12, Ventana 7, Barra superior 12 y Fila de remedio 8, con el estado Nuevo). El encabezado del Inicio pasó a ser una instancia de la Barra superior en todas las pantallas, como el resto.
- **Notas corregidas:** nueve notas describían comportamientos que habían cambiado después: el guardado al salir del índice, los segundos de espera de la cámara, el permiso de cámara negado, el micrófono del campo, el movimiento reducido y el foco, entre otras. Ahora dicen lo que hace el diseño vigente, y los usos de cada componente se volvieron a contar.
- **Estados sumados después:** el aviso de que la persona ya tiene un remedio con el mismo principio activo, que aparece al guardar, y el índice cuando el prospecto cambió. También el permiso de micrófono, el micrófono apagado y el remedio que todavía no está explicado, que muestra solo el prospecto original. También la hoja "¿No es este?", la ficha ya elegida, el nombre dictado y el índice sin conexión. Los últimos son la lista completa, el menú de un remedio sin guardar, la ficha cuando no se cuida a nadie y quitar sin conexión.
- **Los últimos estados:** el párrafo del prospecto siempre a la vista, la voz apagada, "¿Te sirvió?" y el aviso de que no se pudo leer en voz alta, que es el Error Toast de la Extra 6.

![Párrafo a la vista, voz apagada, ¿Te sirvió? y el aviso de error](img/estados-ajustes-y-error.png)

- **[Tema oscuro](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=212-12297):** 6 pantallas (Inicio, índice, respuesta, párrafo citado, ficha y Ajustes). La app sigue el tema del teléfono, sin un ajuste propio. Las 54 no se dibujaron: el plan gratis de Figma no cambia de tema con un clic, y cada cambio habría que hacerlo dos veces.

![Seis pantallas en tema oscuro](img/tema-oscuro.png)

- **[Letra muy grande](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=149-8426):** Inicio, ficha, índice y respuesta con la letra al 200 %. En el Inicio, el bloque de escanear pasa a una fila y queda un solo botón para preguntar: así se ven los remedios guardados sin deslizar.
- **[Lector de pantalla](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=152-9660):** qué se lee en cada pantalla y en qué orden, qué se anuncia solo y a dónde va el foco. Si el lector está activo, la lectura en voz alta de la app no arranca sola.
- **Presionado y deshabilitado:** seis de los componentes más tocados no mostraban que el toque había llegado. Ahora tienen el estado Presionado, y el Botón de voz, el Botón redondo y el Bloque de escanear también Deshabilitado.
- **Grupo de opciones:** componente nuevo que junta 2 o 3 opciones de las que se elige una. Antes, al tocar "Para Mamá" quedaba marcada también "Para mí".
- **Linterna:** componente nuevo de la cámara. El rótulo dice lo que hace ("Prender la linterna", "Apagar la linterna"), así el estado no depende del color.
- **Foco:** el doble anillo se dibujaba como uno solo y en el botón negro no se distinguía; en la cámara no se veía. Está corregido en todo el sistema.
- **Dos íconos que decían otra cosa:** mientras la app escucha, el botón mostraba una pausa y al tocarlo termina: ahora es un cuadrado. Y "Para mí" llevaba el ícono de dos personas: ahora lleva una.

![Cuatro pantallas con la letra al 200 %](img/letra-muy-grande.png)

![Recursos exportados](img/recursos.png)

## Decisiones

- **Notas con pines numerados (N1):** se eligió sobre *N2 · Medidas y globos* (líneas rojas con globos: más técnica, pero tapa la pantalla) y *N3 · Ficha en tabla* (cómoda para copiar a un ticket, pero se separa de la pantalla).

![Variantes de notas](img/variantes-notas-N.png)

*Esta imagen es anterior al cambio de prospecto: muestra las opciones que se compararon, no la dosis vigente.*

- **Buscar por nombre y después elegir la dosis, con micrófono (S2 + micrófono):** se eligió sobre *S1 · Lista mientras escribís* (rápida, pero mezcla dosis parecidas) y *S3 · Decirlo en voz alta* como acción principal. Del S3 quedó el micrófono como opción dentro del campo. Elegir la dosis es un paso más, pero evita abrir el prospecto de otra dosis.

![Variantes de buscar por nombre](img/variantes-buscar-S.png)

- **Lo que se corrigió en la revisión:** el permiso de cámara todavía ofrecía "uso una foto", que se había sacado en UX-10; la cámara leía sola a los 2 s y no daba tiempo a tocar "¿La caja no tiene código?" (ahora 4 s); había 4 puntos de inicio repetidos sin nombre; las opciones de elección y el interruptor no cambiaban al tocarlos.
- **Límites del prototipo, a propósito:** trae un solo prospecto (los otros remedios abren una nota que lo dice), lo que se escribe o se dicta ya viene puesto, el tamaño de letra solo cambia el ejemplo del primer uso, y el botón para llamar no llama porque el número es real.

## Claves de la tarea

- Anotar a mano obligó a escribir decisiones que no estaban en ninguna pantalla, como qué pasa si la cámara no lee el código en 8 segundos o si un remedio tiene una sola dosis.
- La revisión final encontró dos restos de tareas anteriores (la foto del prospecto y un tiempo de cámara muy corto) que solo se veían recorriendo el prototipo entero.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con cinco links: la sección de hand-off en Figma, el prototipo, el caso de estudio en Vercel, el registro de horas del portal y esta carpeta.
- El registro de horas solo se abre con sesión en el portal de FlyRank; la nota de la entrega lo aclara.
