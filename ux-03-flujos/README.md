# Semana 3 · UX-03 Usuarios, trabajos y flujos

## Qué pedía

A partir de la investigación, definir 1 o 2 usuarios principales con una frase de trabajo a resolver ("Cuando..., quiero..., para..."), armar el mapa de la app con todas las pantallas agrupadas y dibujar 3 flujos: la tarea principal, el primer uso y una recuperación (error, estado vacío o deshacer), con cada punto de decisión anotado.

**Cómo se evaluaba:** las frases salen de hallazgos de UX-02; el mapa cubre todas las pantallas y explica el agrupamiento; los 3 flujos tienen puntos de decisión y al menos un camino que sale mal; alguien de afuera puede seguir cada flujo sin explicación.

## Qué hice

![Usuarios y trabajos a resolver](img/usuarios.png)

Todo está en la sección *IA & Flows · UX-03*, página 1 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-182).

- **Usuarios y trabajos:** la persona mayor que toma varios remedios y quien la cuida, cada una con su frase y los hallazgos de los que sale. Detalle en [`usuarios.md`](usuarios.md).
- **Inventario y mapa:** 26 pantallas en 6 grupos, con el porqué de cada grupo y desde dónde se llega a cada una. Detalle en [`mapa.md`](mapa.md).
- **3 flujos anotados:** escanear la caja y entender la dosis, primer uso y cuando algo sale mal. Cada decisión lleva un número y una nota con la ley de UX que la respalda. Versión en texto y en Mermaid en [`flujos.md`](flujos.md).
- **Revisión de calidad:** dónde se cumple cada punto de la checklist (carga, vacío, error, éxito, deshacer, una acción principal y accesibilidad).
- **Al día con lo que vino después:** en la pasada de control antes del capstone, el flujo 1 quedó como el prototipo final: después de escanear aparece la ficha "¿Es este remedio?", ahí se guarda, y las respuestas se abren desde el Inicio. La foto del prospecto salió (UX-10): si la caja no tiene código o no se lee, se busca el remedio por su nombre. El inventario, el mapa y los textos de error dicen lo mismo.

![Flujo 1 al día: ficha y guardado antes de las respuestas, buscar por nombre en lugar de la foto](img/flujo-1.png)

## Decisiones

- **Cómo se organiza la app:** se compararon tres formas. Ganó "escanear primero", con un botón grande y los remedios guardados en la misma pantalla. Se descartaron las tres pestañas (con letra grande la barra ocupa lugar fijo y compite con escanear) y "por persona" (suma un paso a la mayoría, que se cuida a sí misma).
- **Los errores no son una sección:** aparecen donde ocurre el problema y siempre ofrecen una salida: buscar por nombre, abrir lo guardado, reintentar o ir al párrafo original.
- **Deshacer en vez de confirmar:** quitar un remedio no pregunta antes, porque una confirmación se contesta "sí" sin leer. En el Inicio queda un aviso con "Deshacer" hasta que la persona sale. Al principio duraba 10 segundos, que es poco para quien lee despacio.

## Claves de la tarea

- Cada frase de trabajo nombra el hallazgo de UX-02 del que sale, así ninguna decisión queda sin respaldo.
- El flujo de recuperación cubre tanto errores (sin conexión, prospecto no encontrado, respuesta dudosa) como el estado vacío y deshacer.
- Una revisión de contraste posterior llevó todo el texto del archivo a AA, con un mínimo de 5,04:1.

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link a la sección *IA & Flows · UX-03* del Figma.
- Después de entregar se revisó el contraste de todo el archivo: el gris de las etiquetas chicas pasó de #777777 a #666666, las notas de las secciones pasaron a un gris claro y las opciones descartadas dejaron de estar transparentes. La sección de exploración quedó afuera porque guarda estilos que no se eligieron.
