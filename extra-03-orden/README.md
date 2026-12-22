# Semana 4 · Extra 3 · Ordenar un archivo desprolijo

## Qué pedía

FlyRank da un archivo de Figma real de la empresa (un panel de USAdrop, un servicio de dropshipping) para dejarlo impecable. Hay que borrar las capas ocultas y sin uso, renombrar cada marco y componente con una convención estricta (por ejemplo "Button / Primary / Large / Default"), ordenar las páginas con una jerarquía lógica y escribir una nota de traspaso de 3 puntos para que cualquiera encuentre cualquier cosa en 5 segundos. Se entrega el archivo limpio y un video de 2 minutos que recorra la estructura.

**Cómo se evaluaba:** según el foro, el archivo ya parece ordenado a simple vista; se mira qué tan a fondo se encuentra y se arregla lo que no está bien nombrado o agrupado.

## Qué hice

![Nota de traspaso en la portada](img/despues-nota-de-traspaso.jpg)

Dupliqué el archivo a mis borradores, como indica el foro, y lo limpié con scripts que corrí en Figma desde el navegador, revisando el resultado página por página.

| | Antes | Después |
|---|---|---|
| Páginas | 9 (con 3 divisores vacíos, un mood board vacío y una copia "backup") | 4: 00_Cover, 01_HiFi, 02_Components, 99_Archive |
| Capas | 25.966 | 24.423 |
| Capas ocultas | unas 990 | 306, todas dentro de instancias (se quedan porque son cambios hechos sobre un componente) |
| Nombres genéricos ("Frame 2121453130", "Rectangle 272", "Component 7") | unas 8.800 | 11, todos dentro de instancias de componentes |
| Pantallas con el mismo nombre | 9 "Import List", 3 "My Store", 3 "Orders - Filter" y otras | 0 |
| Títulos como texto suelto sobre las pantallas | 27 | 0: ahora son 13 secciones numeradas |

- **01_HiFi:** las 44 pantallas quedaron en 13 secciones, una por módulo, en el orden de la barra lateral (01 · Navigation … 13 · Academy). Cada pantalla se llama Módulo / Pantalla / Estado, por ejemplo "Payments / Withdrawal History / Default".
- **02_Components:** 14 grupos de botones llamados "Component 1" a "Component 14" pasaron a "Button / Primary / Hover", "Button / Ghost / Disabled", etc., con la propiedad Size (Small, Medium, Large, XLarge). Los 53 componentes sueltos en las pantallas pasaron a "Icon / nombre / px" o a nombres por tipo ("Chart / Paid Orders / Numbers"). Los cimientos quedaron en una sección (tipografía, colores, grillas, colores de marca) y los componentes en otra.
- **Capas internas:** se nombran por función y primer texto: "Row · Order Date", "Stack · Payment Status", "Card Surface", "Divider", "Photo", "Icon".
- **99_Archive:** el diseño viejo y la copia "backup" quedaron en una sola página, en dos secciones marcadas como archivo, en vez de borrarse.
- **00_Cover:** la portada quedó como miniatura del archivo y al lado está la [nota de traspaso](nota-de-traspaso.md), con una tabla de la convención.

![01_HiFi con las secciones y las pantallas renombradas](img/despues-hifi-secciones.jpg)

![02_Components con los botones renombrados](img/despues-componentes.png)

**Antes:**

![Dashboard antes](img/antes-dashboard.jpg)

![UI Guideline antes](img/antes-ui-guideline.jpg)

## Decisiones

- **Convención N3, barras y secciones:** se eligió sobre *N1 · Solo barras* (renombra, pero deja el lienzo con títulos sueltos) y *N2 · Con número de flujo* ("P03.2 · Payments · Refund Registration": ordena por recorrido, pero los números se rompen cada vez que se agrega una pantalla). Con N3 el número va en la sección, que cambia poco, y el nombre de la pantalla queda estable.
- **Archivar en vez de borrar:** "Old Design" y "backup" no se usan, pero alguien puede necesitar ver cómo era antes. Quedan en 99_Archive, marcadas como "do not edit".
- **Nombres corregidos, no solo ordenados:** había pantallas mal nombradas ("Payments Order" que en realidad era el historial de retiros, "Order - Sync" que era la lista de POD), errores de tipeo ("Quoation", "Souring Step II", "Brend") y etiquetas de los botones que decían "Primary" sobre los botones Secondary y Ghost. Todas se corrigieron.
- **Lo que no se tocó:** las capas ocultas y los nombres dentro de instancias, porque cambiarlos obliga a desconectar el componente. Los íconos repetidos como componentes dentro de las pantallas quedaron anotados en la nota de traspaso para una segunda vuelta.
- **Sin video:** la consigna pide un video de 2 minutos en Loom. No se grabó; en su lugar, la nota de traspaso está en la portada del archivo y este README muestra el antes y el después.

## Claves de la tarea

- El archivo "parecía ordenado" porque los marcos de afuera tenían nombre; el desorden estaba adentro: 8.800 capas genéricas y nombres que no coincidían con la pantalla.
- Pasar los títulos sueltos a secciones hizo que el archivo se ordene solo en el panel de capas, sin depender de dónde esté cada cosa en el lienzo.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con dos links: el [archivo ordenado en Figma](https://www.figma.com/design/l3eKQD2fPWEv9cMWcIO23N) (cualquiera con el link puede verlo) y esta carpeta.
- Sin el video de Loom; la nota de la entrega lo aclara y remite a este README.
