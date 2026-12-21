# Registro del uso de IA en UX-06

## Qué se hizo con IA

- **Pantallas:** las armó Claude en el archivo de Figma, con instancias de los componentes del sistema.
- **Contenido:** sin texto de relleno. Las respuestas salen del prospecto de Ibupirac 400 mg aprobado por ANMAT (Disposición 373/2024), con las citas cotejadas. Al principio salían de uno de la AEMPS; el cambio se hizo en la pasada de control.
- **Imágenes:** no se generaron. La app no usa fotos y los íconos son del juego propio.
- **Crítica:** se la pidió al agente de Figma (otra IA, no la que armó las pantallas) sobre el grupo "Tarea principal". La consigna fue no tocar el archivo y devolver 8 críticas con pantalla, problema y cambio. Respondió en 35 segundos y no modificó nada.

## Prompt usado

> No cambies nada del archivo: solo quiero una crítica escrita. Estas son las pantallas en alta fidelidad de Fármakon, una app que explica el prospecto de un remedio con palabras simples para personas mayores y quienes las cuidan. Revisalas como diseñador senior y dame 8 críticas concretas y accionables sobre jerarquía visual, legibilidad para baja visión, consistencia de espacios y tipografía, contraste y claridad de las acciones. Para cada una: pantalla, problema y cambio propuesto. Respondé en español.

## Qué se aceptó y qué no

| # | Pantalla | Crítica del agente (resumida) | Decisión | Qué se hizo y por qué |
| --- | --- | --- | --- | --- |
| 1 | L1 Inicio | "Para mí" y "De Mamá" a 15 px y en gris. | En parte | Pasa a 18 en el componente Fila de remedio. Queda en texto secundario (7:1): la inicial y el nombre ya ordenan la lectura. |
| 2 | E1 Cámara | "Mi caja no tiene código" no dice qué hace el botón. | Aceptada con corrección | Pasa a "Sacar una foto del prospecto", igual en el Inicio. El agente proponía "foto de la caja", pero la salida es fotografiar el papel del prospecto. |
| 3 | E2 Abriendo | Dos tarjetas vacías ocupan más que el mensaje. | En parte | Un solo esqueleto, debajo de la barra, sin porcentaje. El esqueleto se queda porque anticipa la forma de la respuesta. |
| 4 | R1 y R4 | El nombre a 35 domina; la respuesta de 18 junta todo en un párrafo. | Aceptada | Nombre a 28, respuesta a 22 y cada dato en su línea, sin reformular el contenido. |
| 5 | R1 Respuestas | Propone Escuchar junto a la tarjeta y "Siguiente pregunta" como botón principal; espacios desparejos. | Rechazada en parte | Escuchar sigue como botón principal: es lo que más necesita quien lee con dificultad (observación 8 de UX-04). Sí se aceptó pasar "¿Cuándo consultar al médico?" a botón de texto y usar el mismo espacio (12) en todas las pantallas. |
| 6 | R2 Párrafo citado | El resumen omite el límite diario; las dos citas repiten el encabezado. | Aceptada | Resumen completo y rótulos "Dosis e intervalo" y "Personas mayores". |
| 7 | R4 Escuchar | La pista de avance tiene 1,2:1; el botón central es solo un ícono. | En parte | La pista pasa a borde fuerte (3,55:1) y se suma el tiempo. No se puso texto en el botón central: es el único ícono, el más conocido, y ya tiene nombre accesible ("Pausar"); con texto, los tres controles no entran en una fila. |
| 8 | R5 Guardar | La hoja muestra dos remedios como filas tocables y no queda claro qué se guarda. | Aceptada | La hoja muestra solo el remedio que se guarda, la elección "¿Para quién es?" y "Guardar Ibufén". Cambió el componente Ventana. |
