# Verificación de la síntesis

Revisé cada afirmación de `respuesta-claude.md` contra las notas y, cuando hacía falta, contra la fuente original. Tres estados:

- **Bien:** coincide con la fuente.
- **Corregido:** la idea sirve, pero estaba mal dicha o mal respaldada.
- **Cortado:** no se sostiene con las fuentes.

## Correcciones

| # | Lo que dijo la IA | Estado | Por qué |
|---|---|---|---|
| 1 | Hallazgo 1: "la gente no logra entender [la dosis], aunque diga que lo lee" | Corregido | Junta dos estudios distintos como si fueran el mismo grupo. El 68% que dice leer el prospecto es de una encuesta en España (A4). Las que no entendieron la dosis son 20 mujeres de Buenos Aires con un prospecto de paracetamol infantil (A2). A ellas no se les preguntó si leen el prospecto. Queda: "la dosis es la parte que menos se entiende", con cada número atribuido a su estudio. |
| 2 | Tema 1 cita entre comillas a A3: "las secciones más difíciles: dosis, efectos adversos y contraindicaciones" | Corregido | No es una cita del artículo: es mi propia nota resumida. El artículo está en español y lo leí en su ficha en inglés. Se usa como paráfrasis, sin comillas. |
| 3 | Tema 2: índice Flesch "1,04 (muy difícil)" | Corregido | El 1,04 es del artículo (A3). La etiqueta "muy difícil" la agregué yo en las notas. En la escala de Flesch, menos de 30 se considera muy difícil, así que es correcta, pero no es del autor. |
| 4 | Hallazgo 3: la app española "pierde usuarios" | Cortado | Ninguna nota mide usuarios ni descargas. Las reseñas muestran quejas por fallas y por mandar a la web. Queda: "acumula quejas por no cargar o mandar a la web". |
| 5 | Tema 4: "las reseñas peor puntuadas de la app oficial son por fallas de carga y redirección" | Corregido | Yo copié 14 de las 166 reseñas, elegidas por tema. No se puede decir que sean "las peor puntuadas" en general. Queda: "en las 14 reseñas copiadas, la queja principal es que no carga". |
| 6 | Tema 5 usa A2 ("20 mujeres que cuidan niños") como prueba de cuidadores de adultos mayores | Corregido | A2 es sobre cuidar niños. Sirve solo para mostrar que alguien lee el prospecto por otra persona, no para hablar de quienes cuidan adultos mayores. |
| 7 | Hallazgo 4 usa A5 (18% de polimedicados) como prueba de que "la medicación se maneja entre varias personas" | Corregido | A5 habla de cuántos remedios toman, no de quién los maneja. Se separa en dos datos: muchos remedios a la vez (A5) y pedidos de compartir con la familia (M4, M9). |
| 8 | Contradicción "¿Medisafe deja compartir y ver el historial?" con M6 | Corregido | M6 se queja de no poder ver la última toma (historial), no de compartir. La contradicción real es solo entre M8 (se puede compartir) y M4 (pide que se pueda), y puede deberse a versiones distintas o al plan pago. |
| 9 | Necesidad "escuchar en voz alta": "ningún otro producto de las notas lo ofrece" | Corregido | Las notas no dicen si AEMPS CIMA o Medisafe leen en voz alta. Que no aparezca no prueba que no exista. Queda: "lo piden en Be My Eyes (B4) y la norma argentina lo habilita (A1)". |

## Lo que quedó igual

- Los números de A2, A4 y A5 coinciden con las fuentes (revisado en el PDF de A4: el 37% y el 18% son sobre las 117 personas que no leen el prospecto).
- Las citas de las reseñas C, M y B son textuales.
- La contradicción "contraindicaciones difíciles, pero se entienden como pregunta" (A2, A3) está bien y es la más útil para el diseño.
- El tema del pago (Medisafe) es real, pero no entra en el resumen: Fármakon se piensa gratis y no cambia una pantalla.

## Segunda opinión

Gemini es la herramienta de respaldo del proyecto. Para esta síntesis no se usó: la verificación se hizo a mano contra las fuentes.
