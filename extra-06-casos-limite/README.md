# Semana 6 · Extra 6 · Casos límite y estados vacíos

## Qué pedía

Tomar las pantallas propias en alta fidelidad y hacer una lista de 10 situaciones en las que la app se puede romper: que falle la conexión, que una búsqueda no encuentre nada, que haya demasiados elementos o un nombre larguísimo. Con unos 90 minutos de tiempo, diseñar cómo responde la interfaz. La entrega es una página aparte en Figma con 6 estados obligatorios: estado vacío, esqueleto de carga, aviso de error, confirmación de éxito, página 404 y menú de más opciones.

**Cómo se evaluaba:**
- **Estado vacío:** si guía a la persona hacia una acción.
- **Errores:** si los mensajes están en palabras simples y no como "Error 500".
- **Carga:** si el esqueleto tiene la forma real de lo que va a aparecer.

## Qué hice

![Los 10 casos](img/diez-casos.png)

Todo está en la sección [Casos límite · Extra 6](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=96-6292) de la página *Hand-off* del archivo de Figma. El plan gratis de Figma no deja agregar una página nueva, así que va como sección.

- **[Los 10 casos y sus pantallas](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=98-6904):** una tabla con cada caso, qué hace la app y dónde se ve, y una pantalla para cada uno. Todas usan los componentes y tokens del sistema y las pantallas actuales, posteriores a UX-10.
- **Los 6 estados obligatorios:**
  1. **Estado vacío:** Mis remedios vacío con tres pasos para empezar. La acción sigue siendo escanear la caja de arriba, sin sumar un segundo botón negro.
  2. **Esqueleto de carga:** bloques grises con la forma exacta de la respuesta (título, progreso, pregunta, respuesta y cita) y el texto "Abriendo el prospecto oficial…". La barra de arriba y la de preguntar ya funcionan.
  3. **Aviso de error:** abajo, cerca de donde se tocó Guardar. Dice "No se pudo guardar Ibufén", qué hacer y "Reintentar", y queda hasta que se cierra.
  4. **Confirmación de éxito:** aviso verde en el mismo lugar, que dice dónde quedó el remedio y lleva ahí.
  5. **Prospecto no encontrado (404):** el código se leyó pero el prospecto no está en la base oficial. Lleva el ícono de escanear con un signo de pregunta sobre ámbar suave, explica la causa sin culpar a nadie y ofrece sacarle una foto al prospecto de papel.
  6. **Menú de más opciones:** una hoja con 4 acciones en filas de 56 px. "Quitar de Mis remedios" va última y en rojo.
- **Los otros 4 casos:** nombre de remedio larguísimo, 30 remedios guardados (lista con buscador), pregunta hablada que no se entendió y un QR que no es de un remedio.
- **Un arreglo en el sistema:** la Fila de remedio no cortaba el texto, y un nombre largo se salía de la tarjeta. Ahora el nombre ocupa hasta 2 líneas y termina en puntos suspensivos, en las 6 variantes del componente.

![Estados 1 a 4](img/estados-1-a-4.png)

![Estados 5 y 6](img/estados-5-y-6.png)

![Casos 7 a 10](img/casos-7-a-10.png)

## Decisiones

- **Vacío E3, tres pasos:** se eligió sobre *E1 · Texto que señala arriba* (el que sugería yo, más corto) y *E2 · Ejemplo de cómo se verá* (una fila marcada EJEMPLO; alguien podía creer que ya tenía ese remedio guardado). Braian prefirió explicar cómo se usa la app la primera vez.
- **Aviso de error T2, abajo y se cierra a mano:** se descartó *T1* (arriba, lejos del pulgar y tapando el título) y *T3* (se va solo a los 8 segundos; alguien que lee despacio puede no llegar a leerlo).
- **404 P1, la foto como salida:** se descartó *P2* (volver a escanear como acción principal, que casi nunca sirve porque el código ya se leyó) y *P3* (sumaba el número del código y "Avisar que falta", más texto para la misma salida).
- **Ícono I3 para el 404:** Braian pidió un ícono sobre ámbar suave como el de escanear del Inicio. Se eligió el escaneo con un signo de pregunta sobre *I1 · Prospecto con pregunta* y *I2 · Lupa sin resultado*, porque une el error con lo que la persona acaba de hacer.
- **El éxito se va solo y el error no:** la confirmación desaparece a los 8 segundos porque lo guardado sigue en Mis remedios. El error queda porque pide una acción.
- **Quitar pide confirmación:** desde el menú, Quitar abre la Ventana de confirmación del sistema y se puede deshacer durante 10 segundos.

![Variantes del vacío](img/variantes-vacio.png)

![Variantes del aviso de error](img/variantes-aviso.png)

![Variantes del 404](img/variantes-404.png)

![Variantes del ícono del 404](img/variantes-icono.png)

## Claves de la tarea

- Llevar un nombre real de remedio larguísimo a la Fila mostró un problema del componente que en las pantallas no se veía: el texto no se cortaba.
- La mitad de los casos ya tenía una salida parecida en el sistema; lo que cambió fue decir en palabras qué pasó y qué hacer.
