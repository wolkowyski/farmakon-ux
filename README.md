# Fármakon

**La dosis hace la diferencia.**

Fármakon es una app de celular que explica el prospecto de un medicamento en palabras simples, para adultos mayores y para quienes los cuidan. Escaneás el código de la caja, se abre el prospecto oficial y la app te lo explica marcando el párrafo de donde sale cada dato. Si la caja no tiene código, buscás el remedio por su nombre.

El nombre viene del griego *phármakon*, que significaba a la vez remedio y veneno: lo que decide entre uno y otro es la dosis.

> Fármakon no reemplaza al médico ni al farmacéutico. Explica lo que dice el prospecto de cada remedio, pero no cruza tus remedios entre sí ni cambia dosis: para eso te manda a consultar.

## Qué hay en este repositorio

Este repo guarda la **etapa de diseño** del proyecto, hecha en el track de UI/UX Design de la pasantía de FlyRank. Cada carpeta corresponde a una tarea del track y tiene su propio README con lo que pedía la consigna, lo que hice y el link de la entrega.

La app funcional se va a construir después, en un repositorio aparte.

- **Archivo de Figma:** [Fármakon · Diseño UX (FlyRank)](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy)
- **Caso de estudio:** [farmakon-case-study.vercel.app](https://farmakon-case-study.vercel.app), en inglés.

Antes del capstone hice una pasada de control de todo el archivo y de este repo, después una auditoría que comparó cada respuesta con el prospecto y, al final, una revisión del prototipo entero. Las pantallas, el prototipo y el Hand-off quedaron al día con las últimas decisiones, y cada carpeta afectada lo dice en su README.

### De dónde salen las respuestas

Todas las pantallas usan un remedio real de Argentina: **ibuprofeno 400 mg**, con el prospecto de **Ibupirac comprimidos** (Pfizer, venta libre). El texto es el que aprobó la [Disposición ANMAT 373/2024](https://boletin.anmat.gob.ar/enero_2024/Dispo_0373-24.pdf) (anexo del prospecto de comprimidos, páginas 7 a 9 del PDF). En pantalla el título es "Ibuprofeno 400 mg" y la marca va chica debajo, como en la caja.

Lo que el prospecto no dice, la app tampoco lo inventa: no habla de qué hacer si te olvidás una toma ni de si da sueño, y en esas preguntas Fármakon lo dice y manda a consultar. Al principio el diseño usaba un prospecto de España (AEMPS); el cambio se hizo en la pasada de control, y lo entregado en FlyRank quedó como estaba.

### De dónde va a salir el texto en la app

Está decidido para la etapa 2: empezar con 20 o 30 remedios, con el prospecto cargado y las respuestas revisadas a mano. En el resto, la app muestra el prospecto original entero, sin explicación de IA, y lo dice. Leer cualquier código y explicarlo en el momento se descartó: el PDF de Ibupirac, por ejemplo, no deja copiar el texto, y si al leerlo como imagen un 6 pasa por un 8, cambia la dosis.

Antes de programar hay que escanear 10 cajas reales y anotar a dónde lleva cada código y si el prospecto es para el paciente o para el profesional.

## Avance del track

| Tarea | Tema | Carpeta | Estado |
| --- | --- | --- | --- |
| UX-01 | Archivo de trabajo, pitch y herramientas de IA | [ux-01-inicio](ux-01-inicio/) | Entregada |
| UX-02 | Investigación con síntesis por IA | [ux-02-investigacion](ux-02-investigacion/) | Entregada |
| UX-03 | Usuarios, trabajos a resolver y flujos | [ux-03-flujos](ux-03-flujos/) | Entregada |
| UX-04 | Wireframes: IA contra hechos a mano | [ux-04-wireframes](ux-04-wireframes/) | Entregada |
| UX-05 | Sistema de diseño: tokens y componentes | [ux-05-sistema-de-diseno](ux-05-sistema-de-diseno/) | Entregada |
| UX-06 | Pantallas en alta fidelidad | [ux-06-alta-fidelidad](ux-06-alta-fidelidad/) | Entregada |
| UX-07 | La parte de IA: interacción y confianza | [ux-07-superficie-ia](ux-07-superficie-ia/) | Entregada |
| UX-08 | Prototipo navegable | [ux-08-prototipo](ux-08-prototipo/) | Entregada |
| UX-09 | Prueba con usuarios e iteración (sesiones simuladas) | [ux-09-prueba-usabilidad](ux-09-prueba-usabilidad/) | Entregada |
| UX-10 | Accesibilidad y terminaciones | [ux-10-accesibilidad](ux-10-accesibilidad/) | Entregada |
| UX-11 | Caso de estudio | [ux-11-caso-de-estudio](ux-11-caso-de-estudio/) | Entregada |
| UX-12 | Entrega para desarrollo | [ux-12-handoff](ux-12-handoff/) | Entregada |
| Extra | Personas y mapa de recorrido | [extra-01-personas](extra-01-personas/) | Entregada |
| Extra | Recortar el 40% de una pantalla | [extra-02-recorte](extra-02-recorte/) | Entregada |
| Extra | Ordenar un archivo de Figma desprolijo | [extra-03-orden](extra-03-orden/) | Entregada |
| Extra | Matriz de variantes | [extra-04-matriz](extra-04-matriz/) | Entregada |
| Extra | Sprint de sistema de diseño con IA | [extra-05-sistema-ia](extra-05-sistema-ia/) | Entregada |
| Extra | Casos límite | [extra-06-casos-limite](extra-06-casos-limite/) | Entregada |
| Capstone | Resumen del proyecto completo | | Entregada el 22 de diciembre de 2026, esperando aprobación |

## Autor

Braian Wolkowyski, estudiante de Ingeniería en Sistemas de Información en la UTN Facultad Regional Resistencia (Argentina).
