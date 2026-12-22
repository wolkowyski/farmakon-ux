# Semana 6 · Extra 5 · Sprint de sistema de diseño con IA

## Qué pedía

Usar una IA para hacer el trabajo pesado de un sistema de diseño (colores, tipografía, espacio, grilla y estados de componentes) y anotar cada prompt en un registro: qué se pidió, qué devolvió y qué se aceptó, rechazó o cambió. Después, criticar el borrador con MoSCoW, refinarlo y entregarlo como archivo de Figma (tokens claro y oscuro, estilos de texto, espacio y grilla, 5 a 7 componentes con todos sus estados como variantes y una guía de uso con Sí y No) más un DESIGN.md de una página con la filosofía, las decisiones, cómo usarlo, cómo extenderlo y una guía de prompts. Presentarlo a un grupo era opcional.

**Cómo se evaluaba:**
- **Prompts:** si se iteró sobre los prompts o se aceptó la primera respuesta.
- **Precisión:** si los colores pasan AA y si la escala tipográfica es coherente.
- **Componentes:** si las variantes están bien nombradas para desarrollo.
- **Documentación:** si alguien que no conoce el archivo lo entiende en 5 minutos.

## Qué hice

![Guía de uso, reglas 1 a 4](img/guia-1.png)

Completé el sistema de Fármakon que empezó en UX-05, en vez de hacer uno nuevo. Todo está en la página *UI, Design System, Prototype* del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-2).

- **[Registro de prompts](registro-de-prompts.md):** 5 temas (color, tipografía, espacio y grilla, estados, guía de uso), cada uno con al menos dos vueltas y color con tres. Las respuestas las dio Claude. Cada contraste lo comprobé con [un script](scripts/contraste.py): en la primera vuelta la IA dijo que todo cumplía AA y fallaban 6 de 11 pares.
- **[Crítica con MoSCoW](critica.md):** lo que faltaba, ordenado en Debe, Debería, Podría y No por ahora, con lo que pasó con cada punto.
- **Componentes con estados:**
  - **Ventana:** de 2 a 6 variantes. Suma Enviando (el principal en Cargando y el secundario bloqueado para que no se toque dos veces) y Error (mensaje arriba de los botones y "Probar de nuevo").
  - **Barra superior:** de 3 a 9 variantes, con Normal, Presionado y Foco. En la cámara el anillo de foco es blanco.
  - **Botón, Campo y Tarjeta:** ya tenían sus estados desde el Extra 4 (40, 36 y 12 variantes).
- **Grilla:** 4 columnas, márgenes de 24 y medianil de 16, con las variables `grilla/columnas`, `grilla/margen` y `grilla/medianil` y el estilo "Grilla/Teléfono 4 columnas" conectado a ellas.
- **Colores:** los 36 pares revisados en los dos temas cumplen AA ([resultados](scripts/contraste-resultados.json)). En el bloque de Color quedó una nota sobre el ámbar como forma: siempre con borde de tinta en el tema claro.
- **[Guía de uso](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=92-3460):** 10 reglas numeradas, cada una con un Sí y un No hechos con los componentes reales. Arriba tiene un recuadro "Cómo leer este archivo en 5 minutos".
- **[DESIGN.md](DESIGN.md):** filosofía, decisiones con su porqué, cómo usarlo, cómo extenderlo y la guía de prompts.
- **[Opciones comparadas](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=88-8681):** la sección *Sistema completo · Extra 5* guarda las 15 opciones de las 5 decisiones, con la elegida en verde.

![Ventana con sus 6 variantes](img/ventana.png)

![Barra superior con sus 9 variantes](img/barra-superior.png)

![Grilla en el Design System](img/grilla.png)

![Nota del ámbar en el bloque de Color](img/ambar-con-borde.png)

![Cómo leer el archivo](img/como-leer.png)

![Guía de uso, reglas 5 a 8](img/guia-2.png)

![Guía de uso, reglas 9 y 10](img/guia-3.png)

## Decisiones

- **Completar el sistema existente (S1):** se descartó armar uno nuevo desde cero, que repetía UX-05, y una mitad y mitad que dejaba dos sistemas.
- **Ventana V2, con error:** se descartó V1 (sin error, que quedaba suelto en la pantalla) y V3 (sumaba un tipo Peligro, pero hoy ninguna acción borra sin poder deshacer).
- **Barra superior N2, foco y presionado:** se descartó N1 (solo foco, sin respuesta al toque) y N3 (sumaba una línea al desplazar, que no resolvía ningún problema visto).
- **Grilla G1, 4 columnas:** se descartó G2 (6 columnas, más angostas que un toque de 48) y G3 (una sola columna, que no sirve para dos tarjetas por fila).
- **Ámbar A1, se mantiene:** se descartó A2 (un ámbar más oscuro, `#A86B0C`) y A3 (tinta). Las tres opciones salieron de una medición mía incompleta: tomé el relleno ámbar (1,86 a 1) sin el borde de tinta de 1,5 px que ya tenía el segmento (17,4 a 1). Con el borde, la forma cumple el 3 a 1 de WCAG 1.4.11, así que se quedó el ámbar, que es el que prefería Braian. Llegué a pasar la barra a tinta y al hacerlo vi el borde.
- **Guía U2, por regla:** se descartó U1 (por componente, que obliga a saltar entre tarjetas para revisar una pantalla) y U3 (lista sin imágenes, que no muestra cómo se ve el error).
- **Guía como sección y no como página:** el plan Starter de Figma no deja agregar páginas.
- **Qué cambió después:** el botón principal del tema oscuro pasó de ámbar a crema (está en [UX-05](../ux-05-sistema-de-diseno/README.md)). El script se corrió de nuevo y los 36 pares siguen cumpliendo AA. La Ventana sumó la variante Aviso, que flota: hoy son 7.
- **Un arreglo del Extra 4:** al armar las muestras apareció que 28 variantes del Botón no tenían el texto ni el ícono conectados a sus propiedades. Quedaron conectadas.
- **Herramienta:** la consigna sugería DeepSeek; se usó Claude.

## Claves de la tarea

- La primera vuelta de cada prompt fue genérica y en color afirmó cumplir AA sin hacerlo. Lo que mejoró las respuestas fue darle el público, la marca y lo que ya existía.
- Verificar con un script y no con la palabra de la IA hizo aparecer los errores de la IA, y también uno mío: medir el relleno de una forma sin su borde da un resultado falso.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con tres links: la Guía de uso en Figma, esta carpeta y el DESIGN.md.
- La nota de la entrega aclara que los prompts los respondió Claude en vez de DeepSeek, que los 36 pares de color cumplen AA, el error de medición del ámbar y el arreglo de los 28 botones del Extra 4.
