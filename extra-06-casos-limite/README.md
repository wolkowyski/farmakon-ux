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
- **[Las variantes](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=96-6293):** una fila por decisión (vacío, aviso de error, 404, ícono, flujo de guardado, marca del remedio nuevo y error al guardar), con la elegida marcada.
- **Los 6 estados obligatorios:**
  1. **Estado vacío:** Mis remedios vacío con tres pasos para empezar. La acción sigue siendo escanear la caja de arriba, sin sumar un segundo botón negro.
  2. **Esqueleto de carga:** después de escanear, la ficha "¿Es este remedio?" ya muestra lo que se sabe: la pregunta, para quién es y Guardar apagado. Solo la tarjeta del remedio tiene bloques grises en el lugar del nombre y los datos, y una frase dice "Buscando el prospecto oficial de la caja."
  3. **Aviso de error:** si se corta la conexión al tocar Guardar, la persona sigue en la ficha. Arriba un aviso dice "No se pudo guardar" y qué hacer, y el botón pasa a "Probar de nuevo". No pierde lo que estaba revisando.
  4. **Confirmación de éxito:** Guardar vuelve al Inicio con un aviso verde, en el lugar de "Ver los 3 remedios", que al tocarlo abre el remedio. El remedio nuevo tiene la etiqueta NUEVO y un halo ámbar que late dos veces y se apaga; tocándolo se abre lo esencial.
  5. **Prospecto no encontrado (404):** el código se leyó pero la app no tiene ese prospecto. Lleva el ícono de escanear con un signo de pregunta sobre ámbar suave, explica la causa sin culpar a nadie y ofrece buscar el remedio por su nombre.
  6. **Menú de más opciones:** una hoja con 4 acciones en filas de 56 px. "Quitar de Mis remedios" va última y en rojo.
- **Los otros 4 casos:** nombre de remedio larguísimo, 30 remedios guardados (lista con buscador), pregunta hablada que no se entendió (la misma hoja "No te entendí" del prototipo, sobre la pantalla del remedio) y un QR que no es de un remedio.
- **Un arreglo en el sistema:** la Fila de remedio no cortaba el texto, y un nombre largo se salía de la tarjeta. Ahora el nombre ocupa hasta 2 líneas y la dosis va abajo, con para quién es, y no se corta nunca: es lo que distingue dos cajas parecidas. En la entrega iba con el nombre y se perdía el final ("875 mg / 1…").

![Estados 1 a 4](img/estados-1-a-4.png)

![Estados 5 y 6](img/estados-5-y-6.png)

![Casos 7 a 10](img/casos-7-a-10.png)

## Decisiones

- **Vacío E3, tres pasos:** se eligió sobre *E1 · Texto que señala arriba* (el que sugería yo, más corto) y *E2 · Ejemplo de cómo se verá* (una fila marcada EJEMPLO; alguien podía creer que ya tenía ese remedio guardado). Braian prefirió explicar cómo se usa la app la primera vez.
- **Aviso de error T2, abajo y se cierra a mano:** se descartó *T1* (arriba, lejos del pulgar y tapando el título) y *T3* (se va solo a los 8 segundos; alguien que lee despacio puede no llegar a leerlo). T2 quedó para los avisos que flotan sobre una pantalla: se usa cuando no se puede leer una respuesta en voz alta ([estado en el Hand-off](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=212-11685)). El error de guardar ya no flota: con R2 queda dentro de la ficha y la acción para reintentar es el botón de abajo.
- **El flujo de guardado se rehízo:** en la primera versión los avisos de guardar salían sobre la pantalla de una pregunta, donde no se guarda nada. Braian lo marcó y propuso el orden: escanear, ver el remedio para confirmar que es el de la caja, guardar y recién después preguntar. De tres formas (*F1 · Confirmar y guardar*, *F2 · Confirmar, con guardar opcional* y *F3 · Como el prototipo*) se eligió F2 con un cambio suyo: Guardar no abre lo esencial, vuelve al Inicio con el aviso y lo esencial se abre tocando el remedio. Se descartó F3 porque nadie revisa que sea el remedio correcto antes de leer.
- **"Solo ver, sin guardar" se queda:** es un link chico debajo de Guardar para consultar algo de una vez, como un remedio prestado, sin llenar Mis remedios. Sin él, quien solo quiere la dosis tendría que guardar y después borrar.
- **Marca del remedio nuevo M3, un pulso corto:** un halo ámbar que late dos veces, en menos de un segundo, y deja solo la etiqueta NUEVO. Se eligió sobre *M1 · Fondo ámbar y etiqueta* (la que sugería yo, sin movimiento) y *M2 · Borde de tinta y etiqueta* (se nota menos). No se usó un titileo que se repita, porque choca con "reducir movimiento" y puede molestar a un adulto mayor; con esa opción activada, M3 no late.
- **Error al guardar R2, en la ficha:** se descartó *R1 · Vuelve al Inicio con el error*, porque se pierde la ficha y para reintentar hay que volver a escanear. R2 usa el mismo patrón que la Ventana con error del sistema.
- **404 P1, con una salida principal clara:** se descartó *P2* (volver a escanear como acción principal, que casi nunca sirve porque el código ya se leyó) y *P3* (sumaba el número del código y "Avisar que falta", más texto para la misma salida).
- **La salida pasó a "Buscar por nombre":** en la entrega, el 404 y el QR que no es un remedio ofrecían sacarle una foto al prospecto. La pasada de control antes del capstone encontró que la foto se había sacado en UX-10 y que la salida vigente, desde UX-12, es buscar por nombre. Braian eligió *F1 · Buscar por nombre* sobre *F2 · Dejar la foto* y *F3 · Buscar por nombre y avisar que falta*. Si el nombre tampoco aparece, sigue la pantalla "No lo encontramos" (1.20).
- **Ícono I3 para el 404:** Braian pidió un ícono sobre ámbar suave como el de escanear del Inicio. Se eligió el escaneo con un signo de pregunta sobre *I1 · Prospecto con pregunta* y *I2 · Lupa sin resultado*, porque une el error con lo que la persona acaba de hacer.
- **El éxito queda hasta salir del Inicio:** en la entrega desaparecía a los 8 segundos. Ahora el aviso abre el remedio y ocupa el lugar de un botón: si cambiara solo, alguien podría tocar otra cosa sin querer. El error también queda, porque pide una acción.
- **Quitar no pide confirmación:** en la entrega abría la Ventana y además se podía deshacer durante 10 segundos. Contradecía a UX-03, que descartaba preguntar porque se contesta "sí" sin leer. Ahora se quita directo y en el Inicio queda un aviso con "Deshacer" hasta que la persona sale. El menú se abre desde adentro del remedio.

![Variantes del flujo de guardado](img/variantes-flujo.png)

![Variantes de la marca del remedio nuevo](img/variantes-marca.png)

![Variantes del error al guardar](img/variantes-error-guardado.png)

![Variantes del vacío](img/variantes-vacio.png)

![Variantes del aviso de error](img/variantes-aviso.png)

*Esta imagen es anterior al cambio de prospecto: muestra las opciones que se compararon, no la dosis vigente.*

![Variantes del 404](img/variantes-404.png)

![Variantes del ícono del 404](img/variantes-icono.png)

## Claves de la tarea

- Llevar un nombre real de remedio larguísimo a la Fila mostró un problema del componente que en las pantallas no se veía: el texto no se cortaba.
- La mitad de los casos ya tenía una salida parecida en el sistema; lo que cambió fue decir en palabras qué pasó y qué hacer.
- Un estado bien diseñado en la pantalla equivocada no sirve: los avisos de guardar tenían sentido recién cuando el flujo de escanear, revisar y guardar quedó en orden.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con dos links: la sección Casos límite en Figma y esta carpeta.
- La nota de la entrega resume los 6 estados, los otros 4 casos, el flujo de guardado rehecho y cómo se usó Claude en la tarea.
