# Semana 6 · Extra 4 · Matriz de variantes de componentes

## Qué pedía

Tomar tres componentes base (Botón, Campo y Tarjeta), definir sus ejes (por ejemplo Tamaño × Jerarquía × Estado), pedirle a una IA la tabla con todas las combinaciones y construir cada variante en Figma. Además, escribir una convención de nombres para que los programadores sepan cómo llamar cada componente en código, como `btn-primary-lg`.

**Cómo se evaluaba:** la consigna no trae criterios aparte. Lo que pide es la biblioteca con todas las variantes de los tres componentes y la convención de nombres documentada.

## Qué hice

![Botón, 40 variantes](img/boton-40.png)

- **Componentes:** amplié los de Fármakon en la página *UI, Design System, Prototype* del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-2). No hice una copia aparte, así las pantallas que ya los usan siguen conectadas.
  - **Botón:** de 12 a 40 variantes. Se sumaron el tipo Peligro, el tamaño Mediano (48) y el estado Cargando.
  - **Campo:** de 6 a 36 variantes. El micrófono dejó de ser una opción suelta y pasó a ser un tipo (Búsqueda con voz), junto a Búsqueda y Texto. También se sumó el tamaño Mediano. Los 4 campos con micrófono de las pantallas se pasaron al tipo nuevo y conservan su interacción.
  - **Tarjeta:** de 3 a 12 variantes. Se sumaron el tipo Remedio y los estados Presionada y Foco.
- **[Biblioteca expandida](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=87-7683):** en la sección *Matriz de variantes · Extra 4*, las 88 variantes en grilla, con filas por tipo y tamaño y columnas por estado. Cada una lleva su nombre en código debajo.
- **[Matriz completa](matriz.md):** la tabla de las 88 combinaciones con su nombre en Figma y en código. La generé con Claude (la consigna sugería DeepSeek) y la comprobé contra Figma: no falta ninguna.
- **[Convención de nombres](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=87-8509)** ([texto](convencion-de-nombres.md)): `componente-tipo-tamaño-estado`, en inglés, en minúscula y con guiones. Tiene 5 reglas y una tabla por componente.

![Campo, 36 variantes](img/campo-36.png)

![Tarjeta, 12 variantes](img/tarjeta-12.png)

![Convención de nombres](img/convencion.png)

## Decisiones

- **Matriz pensada para el celular (B), 88 variantes:** se eligió sobre *A · Como la consigna, web* (147 variantes, con Hover y un botón de 40, pero el Hover no existe en un celular y 40 queda abajo del mínimo de toque de 48) y sobre *C · Mínima con propiedades* (unas 38 variantes, más fácil de mantener, pero no muestra cada combinación, que es lo que pide la consigna).
- **Peligro con borde y no relleno rojo:** usa solo colores que ya existían (error y error suave), y no compite con el botón Principal, que sigue siendo uno por pantalla.
- **Nombres en español en Figma y en inglés en código:** el equipo de diseño piensa en "Principal" y el código ya usa `primary`. La tabla de la convención une las dos cosas.
- **Un arreglo que apareció al revisar:** el anillo de foco de 23 componentes del sistema estaba hecho con dos sombras de tamaño cero, así que no se veía. Ahora es un anillo doble visible (fondo de 3 y tinta de 6), que es lo que pedía el checklist de accesibilidad.

## Claves de la tarea

- Pasar el micrófono de opción suelta a tipo hizo que la matriz sea completa sin dejar variantes escondidas detrás de un interruptor.
- Ver las 88 variantes en grilla dejó a la vista un error que en las pantallas pasaba desapercibido: el foco que no se veía.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con dos links: la sección *Matriz de variantes · Extra 4* en Figma y esta carpeta.
- La nota de la entrega aclara que la tabla se hizo con Claude en vez de DeepSeek y menciona el arreglo del anillo de foco.
- **Corrección posterior (Extra 5):** 28 variantes nuevas del Botón no tenían el texto ni el ícono conectados a sus propiedades. Se conectaron en el mismo archivo, así que el link entregado ya muestra la versión corregida.
