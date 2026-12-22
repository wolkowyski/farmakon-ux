# Semana 5 · UX-06 Pantallas en alta fidelidad

## Qué pedía

Llevar las pantallas clave a su versión final usando solo los componentes y tokens del sistema; si algo falta, se suma al sistema en lugar de despegar un componente. Para la app, 12 pantallas o más, con vacío, error y carga en al menos 3 de ellas. Además, usar IA donde aporte y dejar un registro de qué sugerencias se aceptaron y cuáles no.

**Cómo se evaluaba:** cada elemento sale de un componente o de un token; espacios, alineación y jerarquía de texto son parejos en todas las pantallas; los estados de vacío, error y carga se ven diseñados; el registro de IA tiene al menos una sugerencia rechazada con su razón.

## Qué hice

![Inicio, cámara, ficha del remedio, guardado, índice, respuesta y párrafo citado](img/tarea-principal.png)

Todo está en la sección *UI · UX-06 y UX-07*, página 2 del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=1-188).

- **21 pantallas:** primer uso (5), tarea principal (8) y estados de las tres pantallas clave: Inicio (vacío, carga y sin conexión), Escaneo (cámara apagada, ficha cargando y código que no se lee) y Respuestas (no está en el prospecto, tarda y error).
- **Al día con lo que vino después:** en la pasada de control antes del capstone, estas pantallas se cambiaron por las vigentes: el Inicio de UX-10 (sin la foto del prospecto y con la barra para preguntar), las respuestas de UX-07, la ficha "¿Es este remedio?" con su guardado de la Extra 6 y "Buscar por nombre" como salida cuando el código no sirve. La auditoría de diciembre sumó la linterna, "No es este" en la ficha y el Inicio sin conexión con todos los remedios.
- **Sistema extendido:** 8 componentes nuevos (barra superior, botón de ícono, bloque de escanear, esqueleto de carga, opción de elección, punto de lista, control de tamaño y marco de cámara) y 4 tokens nuevos (fondo y texto de la cámara, velo y borde grueso). Quedaron documentados en el cuadro del sistema de UX-05, que pasó a tener 17 componentes.
- **Crítica con IA:** el agente de Figma revisó la tarea principal y devolvió 8 críticas: 4 aceptadas, 3 en parte y 1 rechazada en parte. Detalle en [`ia/registro-ia.md`](ia/registro-ia.md).
- **Revisión de calidad:** los 450 colores de las pantallas salen de variables, todos los textos usan un estilo, no hay nada despegado, los espacios son iguales en todas y el texto más bajo tiene 6,37:1.

## Decisiones

- **Inicio con el bloque claro, centrado:** se compararon tres estilos del bloque de escanear (tinta, ámbar y claro con borde) y se eligió el claro, con borde grueso y 300 de alto contra 76 de cada fila. En una segunda vuelta se probaron tres arreglos del contenido (centrado, en fila y compacto): quedó el centrado, con el ícono sobre ámbar suave en lugar de tinta, porque el bloque se leía corrido hacia un lado. Se descartaron tinta, por ser la superficie más pesada de la app, y ámbar pleno, porque el ámbar marca las citas.
- **Bienvenida con halo:** la cápsula del logo quedaba sola sobre el fondo. Se probaron tres fondos (halo, pantalla partida y tarjeta) y quedó un halo de ámbar suave detrás de la cápsula, que le da peso sin agregar otra caja. En el aviso, el título y la lista de lo que hace la app se separaron más para que no se lean pegados.
- **Escuchar sigue siendo la acción principal:** el agente propuso poner "Siguiente pregunta" como botón principal. Se rechazó porque escuchar es lo que más necesita quien lee con dificultad, como mostró UX-04. En UX-07 el botón principal pasó a ser "Preguntar hablando" y Escuchar quedó como un ícono; después volvió a llevar la palabra, dentro de la tarjeta de la respuesta (está contado en [UX-08](../ux-08-prototipo/README.md)).
- **La cámara con panel claro:** en el error de escaneo, el mensaje y los botones van en un panel claro sobre la vista oscura, así el botón principal en tinta se sigue viendo.

## Claves de la tarea

- Armar todo con instancias obligó a sumar 8 piezas al sistema; ninguna pantalla tiene elementos sueltos.
- La crítica de otra IA encontró problemas reales que la revisión propia no había visto, como la pista del reproductor con 1,2:1 de contraste y la hoja de guardar con dos remedios.
- Una sugerencia del agente traía un error de contenido ("foto de la caja" en lugar de "foto del prospecto"): se aceptó la idea y se corrigió el texto.

## Entrega

- Entregada en FlyRank el 20 de diciembre de 2026, con el link a la sección *UI · UX-06 y UX-07* del Figma y a esta carpeta. La nota para los revisores resume las 20 pantallas, los estados, la revisión de calidad y el registro de la crítica de IA.
