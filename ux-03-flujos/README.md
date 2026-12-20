# UX-03 · Usuarios, trabajos a resolver y flujos

**Semana 3 · Carga estimada: 5 h**

## Qué pedía la consigna

- A partir de la investigación, definir 1 o 2 usuarios principales con una frase de trabajo a resolver cada uno ("Cuando..., quiero..., para...").
- Armar la arquitectura de información: un mapa del sitio o inventario de pantallas agrupado en secciones.
- Dibujar 3 flujos en Figma o FigJam: la tarea principal, el primer uso y un flujo de recuperación (error, estado vacío o deshacer). Anotar cada punto de decisión.

**Entregable:** la página IA & Flows con las frases de trabajo, el mapa de la app y los 3 flujos anotados.

**Criterios de evaluación:** las frases salen de hallazgos de UX-02; el mapa cubre todas las pantallas que se van a diseñar y dice por qué se agrupan así; los 3 flujos tienen puntos de decisión y al menos un camino que sale mal; alguien de afuera puede seguir cada flujo sin que se lo expliquen.

## Qué hice

Todo está en la sección *IA & Flows · UX-03* de la página 1 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy), con el mismo estilo de cuadros que UX-02.

- **Usuarios y trabajos:** 2 usuarios, cada uno con su frase y los hallazgos de UX-02 de los que sale. Detalle en [`usuarios.md`](usuarios.md).
- **Inventario:** 26 pantallas en 6 grupos, con el porqué de cada grupo. Detalle en [`mapa.md`](mapa.md).
- **Cómo se organiza la app:** probé 3 formas (escanear primero, tres pestañas y por persona) y elegí la primera. Las otras dos quedan en el mismo cuadro como registro de la decisión.
- **3 flujos anotados:** tarea principal, primer uso y recuperación, cada decisión con la ley de UX que la respalda. Versión en texto en [`flujos.md`](flujos.md).
- **Revisión de calidad:** una checklist de estados (carga, vacío, error, éxito), deshacer, acción principal y accesibilidad, con dónde se cumple cada punto.

## Decisiones

- **Escanear primero:** al abrir la app hay una sola decisión y el botón principal es enorme (leyes de Hick y Fitts). Quien cuida a alguien filtra la lista por persona, y ese filtro solo aparece si lo dijo en el primer uso.
- **Los errores no son una sección:** aparecen donde ocurre el problema y siempre ofrecen una salida.
- **Deshacer en vez de confirmar:** quitar un remedio se puede deshacer durante 10 segundos.
- **Cuando la app duda, lo dice:** muestra el párrafo original y sugiere consultar al farmacéutico.

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link a la sección *IA & Flows · UX-03* del Figma.

## Revisión de contraste del archivo

Después de entregar, medí el contraste de todos los textos de las páginas del Figma contra la checklist de calidad (AA: 4.5:1 en texto chico y 3:1 en texto grande):

- El gris de las etiquetas chicas pasó de #777777 a #666666 en los cuadros de UX-01, UX-02 y UX-03, porque sobre crema daba 3.9:1.
- Las notas de las secciones sobre fondo gris oscuro pasaron a un gris claro.
- Las opciones descartadas de UX-03 dejaron de estar transparentes y ahora llevan la etiqueta "Descartada".

Ahora el contraste más bajo de la página 1 es 5.04:1. La sección de exploración quedó afuera, porque guarda estilos que no se eligieron.
