# Auditoría HAX de UX-07

Pautas de Amershi y otros, "Guidelines for Human-AI Interaction" (CHI 2019), tal como las resume el [blog de Microsoft Research](https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design). Se revisaron 11 de las 18.

| Pauta | Resultado | Qué se ve | Qué falta y cómo se arregla |
| --- | --- | --- | --- |
| G1 · Dejar claro qué puede hacer | Pasa | El índice muestra las 5 preguntas y la barra dice "Preguntá lo que quieras" (S1). Antes de buscar avisa que solo usa este prospecto (S5). | — |
| G2 · Dejar claro qué tan bien lo hace | Falla | Ninguna pantalla dice que la explicación puede equivocarse. | Sumar al aviso de primer uso: "Puede equivocarse; cada respuesta trae el párrafo para comprobarla". Medir aciertos en las pruebas de UX-09. |
| G7 · Invocar fácil | Pasa | "Preguntar hablando" está a un toque en el índice y en cada respuesta. | — |
| G8 · Descartar fácil | Pasa | Cancelar mientras escucha (S4), mientras espera (F1) y al reportar (F5). | — |
| G9 · Corregir fácil | Pasa | "Decirlo de nuevo" (S5), "Hablar de nuevo" (F2) y "Algo no está bien", que cambia la respuesta por el párrafo (S3, F5, F6). | — |
| G10 · Acotar ante la duda | Pasa | Si no está en el prospecto, no adivina (F3). Si depende de la edad, pregunta (F4). | — |
| G11 · Mostrar por qué | Pasa | Cada respuesta lleva su cita y abre el párrafo tal cual (S2, S3). | — |
| G15 · Pedir opinión puntual | A medias | Solo se puede opinar cuando algo está mal, con 3 motivos (F5). | Sumar "¿Te sirvió?" con sí y no al terminar de escuchar, sin tapar la respuesta. |
| G16 · Avisar qué pasa al actuar | Falla | "Preguntar hablando" no dice qué pasa con la voz: si se graba o se envía. | En el permiso de micrófono, decir que la voz se pasa a texto y no se guarda. Comprobarlo con usuarios en UX-09. |
| G17 · Controles generales | Falla | No hay un ajuste para ver siempre el texto original ni para apagar la voz. | Sumar en Ajustes "Mostrar siempre el párrafo del prospecto" y "Preguntar hablando: sí o no". |
| G18 · Avisar cambios | Falla | Si se actualiza el prospecto oficial de un remedio guardado, la app no avisa. | Marcar el remedio en Mis remedios con "El prospecto cambió" y mostrar qué sección. |

## Qué cambió después

- **G15:** al terminar de escuchar una respuesta, la misma hoja pregunta "¿Te sirvió?", con Sí y No. Pregunta una sola vez por respuesta, y nunca en "Tomé de más" ni cuando el dato no está en el prospecto. Si toca No, se abre "¿Qué se leyó mal?" con "No la entendí" marcado.
- **G2:** el aviso completo tiene una parte, "Puede equivocarse", que manda a comparar con el prospecto.
- **G16:** el aviso del primer uso dice que los remedios quedan guardados solo en el teléfono, y el permiso de micrófono dice que la voz se pasa a texto y no se guarda.
- **G17:** en Ajustes se puede ver siempre el párrafo del prospecto debajo de cada respuesta y apagar "Preguntar hablando". Con la voz apagada queda un solo botón, para escribir, y el micrófono sale también de "Buscar por nombre".
- **G18:** el índice muestra la fecha del prospecto y, si cambió, qué pregunta hay que volver a leer.
