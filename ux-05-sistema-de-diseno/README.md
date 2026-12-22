# Semana 5 · UX-05 Sistema de diseño

## Qué pedía

Armar la base visual de la app como sistema: una escala de texto de al menos 6 estilos, colores con nombres por su uso y una escala de espacios, todo como variables de Figma con modo claro y oscuro. Sobre eso, 8 componentes o más con variantes (botón, campo, tarjeta y ventana, más cuatro propios del proyecto), cada uno con su nota de uso.

**Cómo se evaluaba:** los colores se aplican con variables de nombre semántico y no con valores sueltos; cada componente tiene al menos 2 variantes y una nota; las escalas de texto y espacio siguen una proporción fija; claro y oscuro cambian bien en una pantalla de ejemplo.

## Qué hice

![La misma pantalla de respuestas en tema claro y oscuro](img/claro-oscuro.png)

Todo está en la sección *Design System · UX-05*, página 2 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-186). Lo elegido queda a la izquierda y el sistema completo, en el cuadro *Sistema de diseño · Fármakon*, a la derecha.

- **Variables:** 32 primitivos (crema, piedra, tinta, carbón, ámbar, rojo, verde de éxito), dos colecciones de tema con los mismos 20 tokens (`color/texto/principal`, `color/accion/principal`, `color/acento/suave`...), 16 de espacio y forma y 6 tamaños de texto. Hoy son 34 primitivos, 24 colores por tema y 20 medidas: lo que se sumó después está en [`tokens.md`](tokens.md).
- **Tipografía:** 10 estilos sobre seis tamaños (15, 18, 22, 28, 35 y 44), cada uno 1,25 veces el anterior. Títulos en Fraunces y el resto en Atkinson Hyperlegible Next.
- **9 componentes:** botón (12 variantes), campo, tarjeta, ventana, cita del prospecto, fila de remedio, progreso de preguntas, reproductor e interruptor. Cada uno con su nota de uso.
- **Claro y oscuro:** la pantalla de respuestas armada con los componentes, en los dos temas.
- **Revisión de calidad:** los 229 colores de los componentes salen de variables, hay variantes de foco, presionado y deshabilitado, el texto pasa AA (mínimo 7,02:1 en claro y 8,83:1 en oscuro) y todo lo que se toca mide 48 o más.

## Decisiones

- **Paleta tinta y ámbar:** fondo crema, botones en tinta y el ámbar para lo que viene del prospecto (las citas) y lo que se está leyendo. Se descartaron el verde de farmacia, que con el ámbar podía leerse como semáforo, y el azul clínico, el color más visto en apps de salud.
- **Títulos en Fraunces, texto en Atkinson:** la marca aparece en cada pantalla y el texto largo usa una letra hecha para baja visión. Se descartaron la escala toda en Atkinson (sin marca) y la de cuerpo 20 (entraba poco texto y obligaba a bajar).
- **Logo con la cápsula inclinada:** ámbar de un lado y tinta del otro, como remedio y veneno. Se descartaron la cápsula recta de la bienvenida, sin color propio, y la F hecha con la cápsula, que se pegaba en tamaño chico.
- **Oscuro como segunda colección:** el plan gratis de Figma permite un solo modo por colección, así que el tema oscuro es una colección aparte con los mismos nombres. En la entrega, el botón principal en oscuro era ámbar con texto en tinta. Después pasó a crema (*O2*): así el ámbar queda para lo que dice el prospecto y lo destacado, igual que en el tema claro. Se descartaron *O1 · Los colores de hoy*, porque el ámbar decía dos cosas a la vez, y *O3 · Negro y más contraste*, que era un tema más para mantener. Hay 6 pantallas en oscuro en el [Hand-off](../ux-12-handoff/README.md).

## Claves de la tarea

- Primero se eligió la paleta verde y después se cambió a tinta y ámbar. Como los componentes usaban tokens, el cambio fue reemplazar los valores de los primitivos, sin tocar ningún componente.
- El anillo de foco necesitó un borde de fondo en el medio: sobre un botón negro, un anillo negro pegado no se ve.
- La cita del prospecto tiene su propio color (ámbar suave) en toda la app, para que se distinga siempre lo que dice el prospecto de lo que explica la app.

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link a la sección *Design System · UX-05* del Figma. La nota para los revisores aclara que el tema oscuro es una segunda colección porque el plan gratis de Figma permite un solo modo. Con esta entrega, el portal marca 5 de 5 tareas para el certificado; falta el capstone.
