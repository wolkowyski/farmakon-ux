# Registro de prompts

Cinco temas, cada uno con al menos dos vueltas de prompt. Las respuestas las dio Claude, el mismo asistente que armó el archivo de Figma, en la conversación del 21 de diciembre de 2026. Cada número de contraste lo comprobé después con [scripts/contraste.py](scripts/contraste.py), porque la IA afirmó cumplir AA en casos que no cumplían.

Cómo leer cada entrada: el prompt tal cual, un resumen de la respuesta con los valores que importan, lo que dio la verificación y qué hice con eso (me quedé, rechacé o modifiqué).

## 1. Color

### v1

> Generá una paleta de colores accesible para una app de salud, con modo claro y modo oscuro.

**Respuesta (resumen):** primario azul `#2563EB`, acento ámbar `#F59E0B`, texto `#111827`, texto secundario `#9CA3AF`, error `#EF4444`, éxito `#22C55E`. Oscuro: fondo `#0F172A`, primario `#3B82F6`, texto secundario `#64748B`. Cerraba con "todos los pares cumplen WCAG AA".

**Verificación:** 6 de 11 pares fallaban.

| Par | Contraste | AA texto (4,5) |
| --- | --- | --- |
| Secundario `#9CA3AF` sobre blanco | 2,54 | Falla |
| Ámbar `#F59E0B` sobre blanco | 2,15 | Falla |
| Blanco sobre ámbar | 2,15 | Falla |
| Error `#EF4444` sobre blanco | 3,76 | Falla |
| Éxito `#22C55E` sobre blanco | 2,28 | Falla |
| Blanco sobre primario oscuro `#3B82F6` | 3,68 | Falla |
| Texto sobre blanco | 17,74 | Cumple |

**Qué hice:** rechacé la paleta entera. Era el azul genérico de "app de salud", no tenía nada de la marca y la frase "todos cumplen AA" era falsa. Me quedé con una idea: separar tokens de texto, fondo y estado.

### v2

> Paleta para Fármakon, app que explica prospectos de remedios a adultos mayores y a quienes los cuidan. Marca: tinta casi negra y ámbar cálido, neutros cálidos tipo crema (nada de grises fríos). Reglas: texto normal 4,5:1 como mínimo, bordes y formas que dan información 3:1, y el texto deshabilitado también 4,5:1 aunque WCAG no lo exija, porque la usan personas con baja visión. El ámbar va como acento y nunca como color de texto sobre fondo claro. En oscuro la acción principal puede ser ámbar con texto tinta. Devolvé tokens semánticos (fondo, superficie, texto/principal, texto/secundario, texto/deshabilitado, accion/principal, acento, estado/error, estado/exito y sus versiones suaves) para claro y oscuro, y para cada par texto/fondo el contraste calculado.

**Respuesta (resumen):** tokens semánticos con primitivos crema, piedra, tinta, carbón y ámbar. Claro: fondo `#F7F5F0`, texto `#1A1A1A`, secundario `#57534C`, deshabilitado `#5F5A53`, acción tinta con texto blanco, acento `#F2B33D`, error `#B3261E`, éxito `#1E7A46`. Oscuro: fondo `#141311`, acción ámbar `#F2B33D` con texto tinta, error `#FF8A80`, éxito `#7FD3A1`. Sugería usar el ámbar también para la barra de progreso y los indicadores.

**Verificación:** los 36 pares revisados en los dos temas cumplen (el texto más bajo es éxito sobre éxito suave en claro, 4,58). Primero había contado una falla: el relleno ámbar del segmento actual de la barra de progreso da 1,86:1 sobre superficie clara, debajo del 3:1 que pide WCAG 1.4.11 para formas que informan. Pero medí solo el relleno. El segmento tiene un borde de tinta de 1,5 px que da 17,4:1, así que la forma cumple. Lo noté recién al cambiar el color en Figma.

**Qué hice:** me quedé con los tokens, que coinciden con los que el sistema ya tenía desde UX-05 y UX-10. Rechacé usar el ámbar sin borde en formas que informan: en claro el ámbar siempre lleva borde de tinta (ver [critica.md](critica.md)).

### v3

> El ámbar `#F2B33D` da 1,86:1 sobre blanco y lo uso en el segmento actual de una barra de progreso. Proponé un ámbar más oscuro que dé 3:1 sobre `#FFFFFF`, `#F7F5F0` y `#FBE9C2`, que siga leyéndose como ámbar y no como marrón.

Este prompt salió de una medición mía incompleta: medí el relleno sin el borde de tinta que ya tenía el segmento.

**Respuesta (resumen):** cinco candidatos entre `#9A6A0A` y `#C2851A`, con la advertencia de que debajo de `#9A6A0A` se lee marrón.

**Verificación:**

| Candidato | Blanco | Fondo crema | Ámbar suave |
| --- | --- | --- | --- |
| `#C2851A` | 3,15 | 2,89 | 2,63 |
| `#B07514` | 3,89 | 3,57 | 3,25 |
| `#A86B0C` | 4,40 | 4,04 | 3,67 |
| `#9A6A0A` | 4,73 | 4,34 | 3,95 |

**Qué hice:** descarté `#C2851A` porque falla sobre crema. `#A86B0C` es el primero que pasa en los tres fondos con margen y quedó como opción A2. Al final no hizo falta: con el borde de tinta el segmento ya cumplía, y Braian prefirió el ámbar de la marca (A1). El segmento sigue en `#F2B33D` con su borde.

## 2. Escala tipográfica

### v1

> Dame una escala tipográfica para una app móvil.

**Respuesta (resumen):** escala 1,2 desde 14 px (14, 17, 20, 24, 29, 35), Inter para todo, interlineado 1,5.

**Qué hice:** rechacé el tamaño base. 14 px de cuerpo es chico para alguien de 75 años con el teléfono a distancia de lectura, y la escala 1,2 deja los títulos muy parecidos al texto.

### v2

> Escala tipográfica para adultos mayores que leen indicaciones de remedios. Cuerpo mínimo 18 px. Títulos con personalidad y serif, cuerpo con una fuente pensada para baja visión. Máximo 10 estilos, nombrados por función y no por tamaño. Que todo funcione con el texto agrandado al 200 %.

**Respuesta (resumen):** razón 1,25 desde 15 (15, 18, 22, 28, 35, 44). Fraunces SemiBold para títulos, Atkinson Hyperlegible para cuerpo. Diez estilos: Display, Título grande, Título, Subtítulo, Cuerpo grande, Cuerpo, Cuerpo destacado, Botón, Leyenda, Etiqueta. Leyenda y Etiqueta en 15 px solo para textos secundarios cortos.

**Qué hice:** me quedé con la escala y los diez estilos, que son los de UX-05. Modifiqué una cosa: la respuesta proponía Etiqueta en 13 px; la subí a 15 para no bajar de ese piso en ningún lado.

## 3. Espacio y grilla

### v1

> Definí un sistema de espaciado y una grilla para una app móvil.

**Respuesta (resumen):** base 8 (8, 16, 24, 32, 40, 48), grilla de 4 columnas con márgenes de 16 y medianil de 16.

**Verificación contra el archivo:** de 189 pantallas de 390 px, 102 usan márgenes de 24 y ninguna usa 16 como margen de pantalla.

**Qué hice:** me quedé con la base 8 pero le sumé 4 y 12, que el sistema ya usa para separar ícono y texto. Rechacé los márgenes de 16 porque no coinciden con lo construido.

### v2

> Tengo esta escala de espacio: 4, 8, 12, 16, 24, 32, 48, 64. Las pantallas son de 390 px y ya usan márgenes de 24. Toques mínimos de 48 px. El contenido es casi siempre una columna: preguntas, respuestas y citas. Proponé tres grillas posibles con su porqué y para qué tipo de pantalla sirve cada una.

**Respuesta (resumen):** G1, 4 columnas con márgenes de 24 y medianil de 16 (columna de 73,5 px). G2, 6 columnas con márgenes de 24 y medianil de 12, para filas con varios elementos. G3, una sola columna de 342 px con márgenes de 24 y ritmo vertical de 8, porque el contenido es lineal.

**Qué hice:** me quedé con las tres para mostrárselas a Braian como variantes y eligió G1. Agregué yo los tokens de grilla (`grilla/columnas`, `grilla/margen`, `grilla/medianil`) para que desarrollo no tenga que medirlos.

## 4. Estados de componentes

### v1

> Listá los estados que tiene que tener un modal y una barra de navegación.

**Respuesta (resumen):** modal: abierto, cerrado, cargando, error, éxito. Barra de navegación: activa, inactiva, hover, presionada, deshabilitada.

**Qué hice:** rechacé casi todo. "Cerrado" no es un estado que se diseñe, "hover" no existe en un teléfono y una barra superior no está "activa" o "inactiva". Me quedé con cargando y error para el modal.

### v2

> Fármakon tiene dos componentes sin estados: Ventana (tipos Confirmación y Hoja inferior; ejemplo: "¿Quitar Enalapril de Mis remedios?") y Barra superior (tipos Inicio, Volver y Cámara). Es solo para celular, sin hover. Ya existen estos estados en otros componentes: Normal, Presionado, Foco, Deshabilitado, Cargando, Error y Enviando. Proponé qué estados agregar a cada uno, cuáles descartar y por qué, pensando en una persona mayor que toca de más o espera sin saber qué pasa.

**Respuesta (resumen):** Ventana: Abierta, Enviando (botón con indicador, el resto bloqueado) y Error (mensaje arriba de los botones), más un tipo Peligro para acciones que borran. Barra superior: Normal, Con desplazamiento (línea abajo cuando la pantalla bajó), Foco en el botón de volver o cerrar y Título largo (dos líneas). Descartaba "Sin conexión" en la barra porque es un aviso de la pantalla, no del componente.

**Qué hice:** me quedé con la lista como base y armé con ella tres combinaciones por componente. Braian eligió V2 para la Ventana (sin tipo Peligro, porque quitar un remedio se puede deshacer) y N2 para la Barra superior (sin la línea al desplazar).

## 5. Guía de uso

### v1

> Escribí las pautas de uso de un sistema de diseño.

**Respuesta (resumen):** diez reglas generales del estilo "sé consistente", "usá el color con intención", "priorizá la accesibilidad".

**Qué hice:** rechacé las diez. Ninguna dice qué hacer en un caso concreto, y nadie sabría si la cumplió.

### v2

> Para Fármakon, escribí pautas de "Sí" y "No" que se puedan comprobar mirando una pantalla. Una por regla, con un ejemplo real de la app. Cubrí: una acción principal por pantalla, ámbar como acento, citas del prospecto, botón de peligro, tamaño de letra mínimo, nada solo por color, y cómo escribir (vos, frases cortas, sin consejos médicos). Basate en estos problemas que ya aparecieron: la dosis máxima no decía la unidad, "Algo no está bien" confundía, la pregunta destacada se distinguía solo por color.

**Respuesta (resumen):** catorce pares Sí y No. Ejemplos: "Sí: Máximo 3 comprimidos enteros al día. No: Máximo 3 por día." y "Sí: un solo botón Principal por pantalla. No: Escanear y Preguntar los dos negros".

**Qué hice:** me quedé con diez y las reescribí con las palabras que usa la app. Braian eligió mostrarlas como diez reglas numeradas (U2). Rechacé cuatro que repetían a otras o que eran de desarrollo (por ejemplo, nombres de clases CSS).
