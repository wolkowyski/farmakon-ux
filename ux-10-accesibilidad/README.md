# Semana 7 · UX-10 Accesibilidad y terminaciones

## Qué pedía

Revisar todas las pantallas clave: el contraste de cada texto y cada elemento que se toca (mínimo AA), que nada dependa solo del color, el tamaño de lo que se toca, el foco y que los campos tengan etiqueta visible, mensaje de error y aviso de lo que está pasando. Lo que falle se arregla en los tokens del sistema de diseño y no pantalla por pantalla. Al final, un repaso de consistencia: espaciados, estilos de texto, radios y tamaño de íconos.

**Cómo se evaluaba:** todo el texto pasa AA y lo que fallaba se arregló a nivel de token; nada se comunica solo con color; los campos muestran etiqueta, error y estados de respuesta.

## Qué hice

![Tabla de auditoría](img/auditoria.png)

La misma tabla, en texto: [auditoria.md](auditoria.md).

Todo está en la sección *Accesibilidad · UX-10* de la página Hand-off del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=67-5692). Los cambios ya están en el [prototipo](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1).

- **Contraste:** revisé 889 textos en 92 pantallas (el más bajo da 5,05 a 1) y 31 pares de tokens en cada tema. Fallaban el texto deshabilitado en los dos temas y, en el oscuro, el texto claro sobre el ámbar fuerte.
- **Tokens corregidos:**
  - `texto/deshabilitado` claro: de piedra/550 (4,27) a piedra/650 #5F5A53 (5,05).
  - `texto/deshabilitado` oscuro: de carbon/450 (3,74) a carbon/400 #A19A8E (4,71).
  - `texto/sobre-acento` nuevo: tinta en los dos temas para lo que va sobre el ámbar fuerte (9,98 en oscuro).
- **Nada solo por color:** la pregunta destacada del índice solo se distinguía por el ámbar. Ahora dice "Empezá por acá".
- **Toques y foco:** 279 elementos tocables, todos de 48 px o más. Bloque de escanear, Cita del prospecto, Interruptor y Control de tamaño no tenían foco y ahora tienen el doble anillo del sistema.
- **Campos:** el campo ya tenía etiqueta, ayuda y error. Sumé el estado *Enviando* y las pantallas 1.14 a 1.17 para escribir la pregunta (vacío, con texto, error "Escribí tu pregunta antes de enviar" y enviando). El botón de teclado de 8 pantallas no llevaba a ningún lado y ahora abre esa pantalla.
- **Botones de ícono:** los 20 tienen un nombre que dice qué hacen.
- **Consistencia:** todos los textos con uno de los 10 estilos; espaciados en la escala 4 a 32; radios 8, 14, 20, 28 y píldora; íconos de 20, 24 y 28 (22 pasaron de 22 a 24 y 6 de 26 a 28).
- **Lo que quedó de UX-09:**
  - La cita tiene borde, flecha y dice "Ver en el prospecto" (A1). En las pantallas del texto del prospecto queda como etiqueta.
  - El Inicio suma la barra para preguntar hablando del resto de la app (B2).
  - "Sacar una foto del prospecto" salió del Inicio y queda en la cámara como "¿La caja no tiene código?" (C2). Así entran los dos remedios en el Inicio.
- **El prototipo ahora:** 30 marcos y 97 conexiones, ninguno sin salida.

![Pantallas corregidas](img/pantallas-corregidas.png)

## Decisiones

- **Cita (A):** se eligió A1, chip con borde y flecha. Se descartaron A2, enlace subrayado (texto chico y menos tocable), y A3, botón con borde (pesaba más que la respuesta).
- **Hablar desde el Inicio (B):** se eligió B2, la misma barra que el resto de la app. Se descartaron B1, micrófono arriba (competía con escanear), y B3, botón debajo de escanear (era el que más le gustaba a Braian, pero B2 se parece a las otras pantallas).
- **Foto del prospecto (C):** se eligió C2. Se descartaron C1, dejarla como estaba (competía con escanear y la foto de un papel grande con letra chica sirve poco), y C3, cambiarla por buscar por nombre.

![Variantes de la cita](img/variantes-a.png)

![Variantes para hablar desde el Inicio](img/variantes-b.png)

![Segunda ronda: dónde va el micrófono](img/ronda2-b2-b3.png)

![Segunda ronda: la foto del prospecto](img/ronda2-foto.png)

*Estas imágenes son anteriores al cambio de prospecto: muestran las opciones que se compararon, no la dosis vigente.*

- **Arreglar en el token y no en la pantalla:** un token nuevo para el texto sobre ámbar en vez de cambiar colores a mano. Así el tema oscuro queda bien en todos lados.
- **Movimiento:** queda una nota para desarrollo. Con "reducir movimiento" activado, todas las transiciones pasan a disolver.

## Claves de la tarea

- La auditoría por pantallas daba todo bien; los problemas estaban en los tokens que todavía no se usaban, como el texto sobre ámbar en el tema oscuro.
- Un botón que no lleva a ningún lado también es un problema de accesibilidad: el de teclado estaba en 8 pantallas.
- Lo que quedó pendiente de la prueba de UX-09 se resolvió acá con variantes elegidas.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con el link de la auditoría en Figma, el del prototipo y el de esta carpeta.
- Quedó anotado que "¿La caja no tiene código?", en la cámara, no llevaba a ninguna pantalla. Se resolvió en UX-12: abre *Buscar por nombre*.
