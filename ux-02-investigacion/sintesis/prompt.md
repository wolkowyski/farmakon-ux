# Prompt de síntesis

Se le pasó a Claude el archivo `notas-crudas.md` (5 artículos, 3 productos y 30 reseñas con ID) en una conversación nueva, sin otro contexto ni búsqueda web.

```
Sos analista de investigación UX. En el archivo están mis notas crudas para Fármakon, una app de celular que explica el prospecto de un medicamento en palabras simples para adultos mayores de Argentina y para quienes los cuidan. Cada nota tiene un ID (A1-A5 artículos, P1-P3 productos, C1-C14, M1-M10 y B1-B6 reseñas). Usá solo estas notas.

Devolvé cuatro secciones:
1. Temas (entre 5 y 7): nombre corto, una frase que lo explique y los IDs que lo respaldan.
2. Contradicciones: lugares donde dos fuentes dicen cosas que chocan, con sus IDs.
3. Necesidades no resueltas: cosas que la gente pide o sufre y que ningún producto de las notas resuelve, con IDs.
4. Cinco hallazgos candidatos para el resumen: cada uno en una frase, con los IDs que lo prueban y una cita textual corta copiada de las notas.

Reglas:
- Cada afirmación lleva al menos un ID.
- Si algo no está en las notas, no lo digas.
- Si usás un número, copialo exacto y poné su ID.
- Marcá con [inferencia] todo lo que deduzcas y no esté dicho literalmente.
```

Por qué así: pedir IDs en cada afirmación hace que la respuesta se pueda revisar línea por línea contra las fuentes, y marcar las inferencias separa lo que dicen las fuentes de lo que interpreta la IA.
