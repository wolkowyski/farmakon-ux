# UX-10 · Tabla de auditoría

| Chequeo | Criterio | Resultado | Arreglo |
|---|---|---|---|
| Contraste del texto en pantalla | 1.4.3 · AA | 889 textos en 92 pantallas. El más bajo da 5,05 a 1. Todos pasan. | Nada que arreglar. |
| Contraste de tokens · tema claro | 1.4.3 · AA | 31 pares revisados. Fallaba el texto deshabilitado: 4,27 a 1. | Nuevo primitivo piedra/650. `texto/deshabilitado` pasa a 5,05. |
| Contraste de tokens · tema oscuro | 1.4.3 · AA | Fallaban el texto deshabilitado (3,74) y el texto claro sobre el ámbar fuerte (1,47). | Nuevo primitivo carbon/400 (4,71). Nuevo token `texto/sobre-acento`, oscuro en los dos temas (9,98), usado en el bloque de escanear ámbar. |
| Contraste de bordes y foco | 1.4.11 · AA | `borde/fuerte` y `foco` dan 3,91 o más en claro y 4,53 o más en oscuro. El ámbar fuerte sobre el fondo da 1,71. | Donde el ámbar marca algo, como la pregunta actual, lleva borde de tinta (desde UX-08). |
| Nada solo por color | 1.4.1 · A | La pregunta destacada del índice solo se distinguía por el ámbar. | La fila destacada dice "Empezá por acá". El resto ya tenía texto o forma. |
| Tamaño para tocar | 2.5.8 · AA | 279 elementos tocables. Todos miden 48 px o más. | Nada que arreglar. |
| Foco visible | 2.4.7 · AA | 4 componentes no tenían estado de foco. | Bloque de escanear, Cita del prospecto, Interruptor y Control de tamaño suman la variante Foco. |
| Campos: etiqueta, error y aviso | 3.3.1 · 3.3.2 · 4.1.3 | El botón de teclado no llevaba a ningún lado y no había estado de espera. | Campo suma Estado=Enviando. Pantallas 1.14 a 1.17, conectadas desde los 8 botones de teclado. |
| Botones de ícono con nombre | 4.1.2 · A | Los 20 botones solo con ícono tienen un nombre que dice qué hacen. | Una capa "Botón de ícono · Ajustes" pasó a "Ajustes". |
| Movimiento | 2.3.3 · AAA | Solo hay disolver, deslizar y Smart Animate entre las hojas de voz. | Nota para desarrollo: con "reducir movimiento", todo pasa a disolver. |
| Cita que no parecía tocable (de UX-09) | 2.5.8 · 1.4.1 | 2 de 3 perfiles simulados no tocaron "Cómo se usa". | A1: chip con borde, flecha y "Ver en el prospecto". |
| Hablar desde el Inicio (de UX-09) | 2.5.1 · uso con voz | El Inicio no tenía cómo preguntar hablando. | B2: el Inicio suma la barra para preguntar. |
| Foto del prospecto | Claridad | El link competía con escanear y la foto de un papel grande sirve poco. | C2: sale del Inicio y queda en la cámara como "¿La caja no tiene código?". |
