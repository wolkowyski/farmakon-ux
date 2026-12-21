# Crítica del sistema con MoSCoW

## Prompt

> Este es el sistema de diseño de Fármakon: tokens de color claro y oscuro, 10 estilos de texto, escala de espacio de 4 a 64, y los componentes Botón (40 variantes), Campo (36), Tarjeta (12), Ventana y Barra superior (sin estados). Estos son los problemas que encontramos en la prueba de usabilidad (UX-09) y en la revisión de accesibilidad (UX-10): [lista]. Criticá el sistema y ordená lo que falta con MoSCoW: Debe, Debería, Podría y No por ahora. Para cada punto decí qué problema real resuelve. No propongas nada que no se pueda comprobar en el archivo.

La respuesta la dio Claude. Cada punto lo comprobé en el archivo de Figma antes de aceptarlo. La columna "Qué pasó" dice cómo terminó.

## Debe

| Punto | Por qué | Qué pasó |
| --- | --- | --- |
| La Ventana no tiene estado Enviando | Si alguien toca dos veces "Quitar" no hay nada que lo frene ni que diga que se está haciendo | Hecho: estado Enviando con el principal en Cargando y el secundario deshabilitado |
| La Ventana no tiene estado Error | Si se corta la conexión al guardar, no hay mensaje diseñado | Hecho: estado Error con el mensaje arriba de los botones y "Probar de nuevo" |
| La Barra superior no tiene foco visible | Quien navega con teclado o lector de pantalla no ve dónde está | Hecho: estado Foco con el doble anillo; en la cámara, anillo blanco |
| El ámbar de la barra de progreso da 1,86 a 1 sobre superficie clara | WCAG 1.4.11 pide 3 a 1 para formas que informan | Era un error de medición: medí solo el relleno. El segmento tiene borde de tinta de 1,5 px (17,4 a 1), así que cumple. Se mantiene el ámbar (A1) y queda escrita la regla: en claro, una forma ámbar que informa lleva borde de tinta |
| 28 variantes del Botón no tenían el texto ni el ícono conectados | En una pantalla nueva no se podía cambiar el texto de esos botones | Hecho: conectadas a las propiedades Texto y Con ícono. Lo encontré al armar las muestras de la Ventana |

## Debería

| Punto | Por qué | Qué pasó |
| --- | --- | --- |
| No hay grilla definida | Desarrollo tiene que medir los márgenes pantalla por pantalla | Hecho: 4 columnas, variables `grilla/columnas`, `grilla/margen`, `grilla/medianil` y estilo "Grilla/Teléfono 4 columnas" |
| Las reglas de uso están repartidas en notas | Nadie las lee todas antes de armar una pantalla | Hecho: Guía de uso con 10 reglas, cada una con Sí y No |
| La Barra superior no muestra el toque | Una persona mayor no sabe si el toque llegó | Hecho: estado Presionado |

## Podría

| Punto | Por qué | Qué pasó |
| --- | --- | --- |
| Tipo Peligro en la Ventana | Para acciones que borran sin vuelta atrás | No se hizo: hoy ninguna acción de la app borra sin poder deshacer |
| Línea en la Barra superior al desplazar | Separa la barra del contenido cuando la pantalla bajó | No se hizo (Braian eligió N2) |

## No por ahora

| Punto | Por qué no |
| --- | --- |
| Estados de hover | La app es solo para teléfono |
| "Sin conexión" como estado de la barra | Es un aviso de la pantalla, ya diseñado en la pantalla 3.1 |
| Animaciones nuevas | Con "reducir movimiento" todo pasa a disolver (nota de UX-10); no hacen falta más |

## Lo que la IA propuso y no acepté

- **Estado "Cerrado" para la Ventana:** una ventana cerrada no se dibuja.
- **Barra "activa" e "inactiva":** una barra superior no tiene esos estados.
- **Bajar Etiqueta a 13 px:** el piso del sistema es 15.
