# Semana 2 · UX-02 Investigación con síntesis por IA

## Qué pedía

Juntar entre 8 y 10 fuentes de investigación de escritorio: al menos 3 productos parecidos con capturas, 2 artículos o informes y 20 reseñas reales. Pasarle las notas a Claude para que saque temas, contradicciones y necesidades, verificar cada afirmación contra las fuentes y cortar lo inventado. Cerrar con un resumen de una página con los 5 hallazgos principales.

**Cómo se evaluaba:** al menos 8 fuentes con atribución; cada hallazgo cita una fuente concreta; la síntesis muestra el prompt y al menos una corrección a la IA; el resumen entra en una página y alguien de afuera puede actuar con él.

## Qué hice

![Resumen de investigación en una página](img/resumen.png)

- **8 fuentes:** 5 estudios y normas (A1 a A5) y 3 productos (AEMPS CIMA, Medisafe y Be My Eyes). Detalle en [`fuentes/articulos.md`](fuentes/articulos.md) y [`fuentes/competidores.md`](fuentes/competidores.md).
- **30 reseñas reales** de Google Play, textuales, con autor, estrellas y fecha: [`fuentes/`](fuentes/).
- **Síntesis con IA:** el [prompt](sintesis/prompt.md), las [notas crudas](notas-crudas.md) que leyó, la [respuesta de Claude sin editar](sintesis/respuesta-claude.md) y la [verificación](sintesis/verificacion.md).
- **Resumen de una página:** [`resumen.md`](resumen.md).
- **Figma:** sección *Research · UX-02*, página 1 del [archivo](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-180).

### Los 5 hallazgos

1. La dosis es la parte que menos se entiende.
2. El problema es cómo está escrito, no el concepto.
3. Escanear la caja ya es posible, pero la app que lo hace en España falla en lo básico.
4. Escuchar en vez de leer es un pedido concreto.
5. Se toman varios remedios a la vez, y hay otra persona que ayuda.

## Decisiones

- **Estilo de los cuadros:** se probaron tres estilos (remedio y veneno, tablero nocturno y cápsula) y después tres versiones de la cápsula. Quedó la cápsula partida con el número en ámbar y un ícono por tema, que pasó a ser la plantilla de todas las tareas. El tablero todo negro cansaba y el contraste alternado mareaba.
- **Capturas de los competidores:** se usaron las imágenes oficiales de Google Play, tal como las publica cada empresa, en lugar de capturas de uso propio.
- **Síntesis separada:** Claude trabajó solo con las notas crudas, en una corrida aparte, para que la verificación fuera contra algo que no se armó a medida.

## Claves de la tarea

- La verificación encontró 9 problemas en la síntesis de la IA. Entre ellos, juntó dos estudios distintos como si fueran el mismo grupo y presentó una nota propia como cita textual.
- Un estudio sobre mujeres que cuidan niños se estaba usando como prueba sobre cuidadores de adultos mayores; quedó acotado a lo que realmente dice.
- El hallazgo de la dosis definió el orden de toda la app: la primera respuesta de cada remedio es "cuánto y cada cuánto".

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link a la sección *Research · UX-02* del Figma.
