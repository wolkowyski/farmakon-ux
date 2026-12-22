# DESIGN.md · Sistema de diseño de Fármakon

Fármakon explica prospectos de remedios a adultos mayores y a quienes los cuidan. El sistema vive en el [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-186), página *UI, Design System, Prototype*.

## Filosofía

Que se pueda leer con el teléfono a distancia de lectura y con la mano que tiembla. Letra grande, una acción por pantalla, cada dato con su fuente. La marca (tinta y ámbar) acompaña, pero nunca es lo único que informa.

## Decisiones clave

| Decisión | Por qué |
| --- | --- |
| Cuerpo en 18 px, nada debajo de 15 | El público lee con dificultad la letra chica del prospecto |
| Fraunces para títulos, Atkinson Hyperlegible para texto | Títulos con carácter; texto pensado para baja visión |
| Texto deshabilitado también en 4,5 a 1 | WCAG lo exime, pero quien lo lee tiene baja visión |
| Toques de 48 px o más (`toque/minimo`) | Menos errores al tocar |
| Foco con doble anillo de 3 y 6 px | Se ve sobre cualquier fondo |
| Grilla de 4 columnas, márgenes 24, medianil 16 | Coincide con el margen de 24 que ya usaban 102 de las 189 pantallas; ninguna usaba 16 |
| Ventana con Enviando y Error | Nadie toca dos veces ni queda sin saber qué pasó |

**Ámbar como forma:** en el tema claro el ámbar solo da 1,86 a 1 sobre superficie, así que una forma ámbar que informa (como el segmento actual de la barra de progreso) siempre lleva borde de tinta de 1,5 px, que da 17,4 a 1. En el tema oscuro el ámbar da 9,14 a 1 por sí solo.

**Ámbar solo para el prospecto:** en los dos temas el ámbar marca lo que dice el prospecto y lo destacado. El botón principal es tinta en claro y crema en oscuro, nunca ámbar.

## Cómo usarlo

1. Usá solo tokens, nunca colores sueltos: `color/texto/principal`, `color/accion/principal`, `espacio/4`.
2. Armá la pantalla de 390 sobre el estilo de grilla "Grilla/Teléfono 4 columnas".
3. Usá los componentes con sus propiedades: Botón (Tipo, Tamaño, Estado), Campo, Tarjeta, Ventana (Tipo, Estado) y Barra superior (Tipo, Estado).
4. Revisá la pantalla con la [Guía de uso](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=92-3460): diez reglas con un Sí y un No.
5. En código, los nombres siguen `componente-tipo-tamaño-estado` (ver Extra 4): `btn-primary-lg-loading`, `modal-confirm-error`, `topbar-back-focus`.

## Cómo extenderlo

- **Un color nuevo:** primero el primitivo, después el token semántico en los dos temas. Correr [scripts/contraste.py](scripts/contraste.py) y no publicarlo si algún par de texto baja de 4,5 o algún borde de 3.
- **Un componente nuevo:** que tenga Normal, Presionado, Foco y Deshabilitado como mínimo, y Cargando o Error si hace algo que tarda o puede fallar.
- **Un estado nuevo:** agregar el valor al eje Estado, no un booleano suelto.
- **Una regla nueva:** solo si se puede comprobar mirando la pantalla, con su Sí y su No.

## Guía de prompts

Lo que funcionó para pedirle cosas a la IA en este sistema (el registro completo está en [registro-de-prompts.md](registro-de-prompts.md)):

| Para | Incluí siempre | Ejemplo corto |
| --- | --- | --- |
| Color | Público, marca, mínimos de contraste, pedir el ratio de cada par | "Tokens semánticos claro y oscuro, texto 4,5, bordes 3, deshabilitado 4,5, con el ratio de cada par" |
| Tipografía | Tamaño mínimo, cantidad máxima de estilos, nombres por función | "Cuerpo mínimo 18, máximo 10 estilos nombrados por uso" |
| Espacio y grilla | Ancho de pantalla, márgenes que ya existen, pedir varias opciones | "Pantallas de 390 con márgenes de 24: tres grillas con su porqué" |
| Estados | Plataforma (sin hover), estados que ya existen, quién lo usa | "Solo celular; estados existentes: Normal, Presionado, Foco..." |
| Guía de uso | Reglas comprobables, un ejemplo real, los problemas que ya pasaron | "Pares Sí y No que se comprueben mirando la pantalla" |

**Siempre:** verificar los números que da la IA, y medir las formas con su borde. En la primera vuelta de color la IA dijo que todo cumplía AA y fallaban 6 de 11 pares.
