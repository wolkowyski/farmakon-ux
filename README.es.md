<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/logo-dark.svg"><img src="docs/img/logo-light.svg" alt="Fármakon, al lado de una cápsula con una mitad ámbar y otra oscura que se abre y se cierra" width="380"></picture>

# Fármakon

**El prospecto de tu remedio, en palabras simples.**

El diseño de una app de celular para personas mayores y para quienes las cuidan. Escaneás la caja, preguntás, y cada respuesta muestra el párrafo del prospecto oficial de donde sale.<br><b><a href="https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1">Abrir el prototipo</a></b>, que anda en el navegador y sin cuenta, o leer el <a href="https://farmakon-case-study.vercel.app">caso de estudio</a>, en inglés. La app todavía no está hecha.

<a href="#en-windows"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-windows-dark.svg"><img src="docs/img/es/download-windows-light.svg" alt="Probalo en Windows" height="46"></picture></a>
<a href="#en-linux-y-macos"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/es/download-linux-dark.svg"><img src="docs/img/es/download-linux-light.svg" alt="Probalo en Linux" height="46"></picture></a>

<a href="https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1"><img src="https://img.shields.io/badge/prototipo-Figma-1A1A1A?style=flat-square" alt="prototipo: Figma"></a>
<a href="https://farmakon-case-study.vercel.app"><img src="https://img.shields.io/badge/caso%20de%20estudio-Vercel-1A1A1A?style=flat-square" alt="caso de estudio: Vercel"></a>
<a href="https://github.com/wolkowyski/farmakon-ux/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/farmakon-ux/ci.yml?branch=main&style=flat-square&label=links%20y%20contraste" alt="CI"></a>
<img src="https://img.shields.io/badge/recorrido%20UI%2FUX%20de%20FlyRank-proyecto%20final%20aprobado-8A5A00?style=flat-square" alt="recorrido UI/UX de FlyRank: proyecto final aprobado">

<img src="https://img.shields.io/badge/Figma-57534C?style=flat-square&logo=figma&logoColor=white" alt="Figma">
<img src="https://img.shields.io/badge/Fraunces%20y%20Atkinson%20Hyperlegible-57534C?style=flat-square" alt="Fraunces y Atkinson Hyperlegible">
<img src="https://img.shields.io/badge/Python-57534C?style=flat-square&logo=python&logoColor=white" alt="Python">

[English](README.md) · **Español**

[El problema](#-el-problema) &nbsp;·&nbsp;
[Qué hace](#-qué-hace) &nbsp;·&nbsp;
[Probalo](#-probalo) &nbsp;·&nbsp;
[Funciones](#-funciones) &nbsp;·&nbsp;
[Cómo se diseñó](#-cómo-se-diseñó) &nbsp;·&nbsp;
[Cómo se controló](#-cómo-se-controló) &nbsp;·&nbsp;
[Límites](#-límites) &nbsp;·&nbsp;
[Preguntas](#-preguntas)

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/es/tour-phone.webp">
  <img src="docs/img/es/tour.webp" alt="El prototipo en uso: se escanea la caja, la ficha pregunta si es este remedio, se guarda para mí, y después se abre la dosis, con el párrafo del prospecto de donde sale" width="100%">
</picture>

<sub>Grabado del prototipo de Figma. El círculo marca cada toque, y las esperas están acortadas.</sub>

</div>

> [!IMPORTANT]
> Fármakon no reemplaza al médico ni al farmacéutico. Explica lo que dice el prospecto de cada remedio, pero no cruza tus remedios entre sí ni cambia dosis: para eso te manda a consultar.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> El problema

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="36" align="absmiddle"></picture><br>La dosis se pierde | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="36" align="absmiddle"></picture><br>Letra chica, palabras difíciles | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/packages-dark.svg"><img src="docs/img/icons/packages-light.svg" alt="" width="36" align="absmiddle"></picture><br>Varios a la vez |
|:---:|:---:|:---:|
| [Un estudio de ANMAT](ux-02-investigacion/fuentes/articulos.md) les dio un prospecto de paracetamol infantil a 20 mujeres que cuidan niños. Ninguna entendió la dosis. | De quienes no leen el prospecto en [una encuesta de España](ux-02-investigacion/fuentes/articulos.md), el 37% dice que es difícil de entender y el 18% que la letra es muy chica. | En [una obra social de Córdoba](ux-02-investigacion/fuentes/articulos.md), el 18% de los afiliados mayores de 64 años toma cinco o más remedios. Muchas veces ayuda otra persona. |

Desde mayo de 2026, [una norma argentina](https://www.argentina.gob.ar/noticias/actualizacion-del-sistema-de-identificacion-digital-en-envases-de-especialidades) pide en la caja de cada remedio un código que abre el prospecto oficial, y llega a medida que se agotan las cajas viejas. El prospecto pasa al teléfono con las mismas palabras que tiene en papel. Este diseño arranca ahí.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> Qué hace

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/source-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/source-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/source-dark.svg">
  <img src="docs/img/es/source-light.svg" alt="Cada frase de la respuesta sobre la dosis, unida a la frase del prospecto de donde sale. Sobre una toma olvidada el prospecto no dice nada, y la app lo dice" width="100%">
</picture>

El prospecto se ordena en seis preguntas: si podés tomarlo, cuánto y cada cuánto, qué hacer si te olvidás una toma, con qué no mezclarlo, qué efectos vigilar y cuándo consultar al médico. Cada respuesta es corta, avisa que la explicó una IA y tiene un botón que abre el párrafo original, sin cambios. Cuando el prospecto no dice nada sobre una pregunta, la app lo dice y te manda a tu farmacéutico.

La dosis hace la diferencia: es el lema de la app y también su nombre. En griego, *phármakon* significaba a la vez remedio y veneno, y lo que decide entre uno y otro es la dosis. Las dos mitades de la cápsula son esas dos.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Probalo

Para el prototipo alcanza con un navegador. El repositorio suma el trabajo que hay detrás de cada pantalla, y dos scripts que lo controlan.

### En Windows

1. Abrí [el prototipo](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1) en cualquier navegador. El panel de la izquierda tiene los cinco recorridos, y con la tecla `R` empezás de nuevo.
2. Para medir los colores y revisar los links, con [Git](https://git-scm.com) y [Python](https://www.python.org) 3:

```powershell
git clone https://github.com/wolkowyski/farmakon-ux.git
cd farmakon-ux
py extra-05-sistema-ia/scripts/contraste.py
py tools/check_links.py
```

### En Linux y macOS

1. Abrí [el prototipo](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1), igual que en Windows.
2. Para medir los colores y revisar los links:

```bash
git clone https://github.com/wolkowyski/farmakon-ux.git
cd farmakon-ux
python3 extra-05-sistema-ia/scripts/contraste.py
python3 tools/check_links.py
```

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Funciones

### ¿Y si el prospecto no lo dice?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/es/voice-phone.webp">
  <img src="docs/img/es/voice.webp" alt="Alguien pregunta hablando si el ibuprofeno da sueño. La app muestra qué oyó y en qué remedio va a buscar. La respuesta es que no está en el prospecto, con un link al texto completo" width="100%">
</picture>

Se puede preguntar cualquier cosa, hablando o escribiendo. Antes de buscar, la app muestra qué oyó y en qué remedio va a buscar. Si la respuesta no está, lo dice en rojo, te manda a tu farmacéutico y ofrece el prospecto entero. Un chat tendría que contestar algo, y por eso, sobre todo, esto no es un chat.

### ¿Puedo tomarlo? ¿Y si tomé de más?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/es/answers-phone.webp">
  <img src="docs/img/es/answers.webp" alt="Tres respuestas. ¿Puedo tomarlo?: no, con problemas de corazón, hígado, riñones, úlcera, alergia a la aspirina o mala coagulación, ni del mes 7 al 9 del embarazo, y con presión alta, preguntar. ¿Con qué no lo mezclo?: anticoagulantes y antiinflamatorios. Tomé de más: llamar ahora o ir a la guardia" width="100%">
</picture>

Quiénes no pueden tomarlo va en una lista, para revisarla de a un punto. «Tomé de más» es un botón rojo arriba de cada remedio, y lleva a una sola acción: llamar al Centro Nacional de Intoxicaciones.

### ¿Y sin internet?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/es/offline-phone.webp">
  <img src="docs/img/es/offline.webp" alt="Sin conexión, el remedio guardado se abre con su dosis y su párrafo. Alguien avisa que la respuesta no coincide, y la app cambia la explicación por el texto original" width="100%">
</picture>

Lo que guardaste se abre igual. Escanear y preguntar se apagan y dicen por qué. Si una respuesta no coincide con su párrafo, lo avisás y la app la cambia por las palabras del prospecto. El primer botón de esa hoja es para quien la abrió porque se siente mal, y lleva a cuándo consultar al médico.

### ¿Y si casi no leo la letra chica?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/big-letters-phone.webp">
  <img src="docs/img/big-letters.webp" alt="Cuatro pantallas con la letra al 200 %: el inicio, la ficha del remedio, las preguntas y la dosis" width="100%">
</picture>

El texto arranca en 18 px, nada baja de 15, y las pantallas están rehechas para la letra al 200 %. La letra, Atkinson Hyperlegible, se hizo para baja visión. Cada respuesta se puede escuchar, más lento o de nuevo, y todo lo que se toca mide 48 px o más.

### Y además

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/folder-dark.svg"><img src="docs/img/icons/folder-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Buscar&nbsp;por&nbsp;nombre</b></td><td>Para una caja sin código. Escribís o decís el nombre, y después elegís la que tenés en la mano.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/activity-dark.svg"><img src="docs/img/icons/activity-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Para&nbsp;otra&nbsp;persona</b></td><td>Cada remedio dice para quién es, y los de cada persona están juntos.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/clean-dark.svg"><img src="docs/img/icons/clean-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Deshacer</b></td><td>Quitar un remedio no pregunta nada. El aviso con «Deshacer» queda hasta que salís.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Fecha&nbsp;del&nbsp;prospecto</b></td><td>Está debajo del nombre. Si el prospecto cambia, queda marcada la pregunta que hay que volver a leer.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Sin&nbsp;cuenta</b></td><td>El diseño guarda tus remedios solo en el teléfono, y la voz no se guarda.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/themes-dark.svg"><img src="docs/img/icons/themes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Tema&nbsp;oscuro</b></td><td>Sigue al del teléfono. El ámbar quiere decir lo mismo en los dos: lo que dice el prospecto.</td></tr></table>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/dark-phone.webp">
  <img src="docs/img/dark.webp" alt="Seis pantallas en el tema oscuro: el inicio, las preguntas, la dosis, el párrafo, la ficha del remedio y los ajustes" width="100%">
</picture>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> Cómo se diseñó

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/path-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/path-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/path-dark.svg">
  <img src="docs/img/es/path-light.svg" alt="Seis pasos, de la investigación a la entrega. Debajo de los cuatro primeros, lo que le corregí a la IA: 9 afirmaciones, 9 rasgos inventados, 4 respuestas escondidas y 7 pares de color" width="100%">
</picture>

Es mi trabajo para el recorrido UI/UX Design de la pasantía de FlyRank: 18 tareas y un proyecto final, aprobado el 26 de diciembre de 2026. Un asistente de IA hizo borradores y armó buena parte, y cada carpeta tiene lo que pedía la consigna, qué hice, qué descarté y por qué. El resto está en el [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy), con las opciones que no quedaron.

| Tarea | Qué hay adentro |
|---|---|
| [UX‑01](ux-01-inicio/) | La idea en cinco frases, y cómo saber si funciona |
| [UX‑02](ux-02-investigacion/) | 5 estudios, 3 productos y 30 reseñas reales, con cada afirmación de la IA revisada |
| [UX‑03](ux-03-flujos/) | Dos tipos de usuario, un mapa de 26 pantallas y 3 flujos |
| [UX‑04](ux-04-wireframes/) | 15 pantallas en borrador, y la versión de la IA al lado de la mía |
| [UX‑05](ux-05-sistema-de-diseno/) | Colores, letra y componentes, en claro y oscuro |
| [UX‑06](ux-06-alta-fidelidad/) | 21 pantallas terminadas, con sus estados vacío, de carga y de error |
| [UX‑07](ux-07-superficie-ia/) | Por qué respuestas guiadas y no un chat, y qué pasa cuando la IA falla |
| [UX‑08](ux-08-prototipo/) | El prototipo: 5 recorridos, 54 pantallas y 17 hojas |
| [UX‑09](ux-09-prueba-usabilidad/) | El plan de prueba, 3 sesiones simuladas, 7 hallazgos y 3 arreglos |
| [UX‑10](ux-10-accesibilidad/) | Contraste, tamaño de los toques, foco y campos |
| [UX‑11](ux-11-caso-de-estudio/) | Cómo se armó el caso de estudio |
| [UX‑12](ux-12-handoff/) | Lo que necesita quien programe: notas, estados, lector de pantalla y 21 íconos |
| [Extra 1](extra-01-personas/) | Tres personas y un mapa emocional, de entrevistas simuladas |
| [Extra 2](extra-02-recorte/) | Sacar 17 de 40 elementos, cada uno con su motivo |
| [Extra 3](extra-03-orden/) | Ordenar un archivo de Figma ajeno, de 25.966 capas |
| [Extra 4](extra-04-matriz/) | 88 variantes de tres componentes, y cómo llamarlas en el código |
| [Extra 5](extra-05-sistema-ia/) | El sistema de diseño con una IA: cada pedido, y qué volvió mal |
| [Extra 6](extra-06-casos-limite/) | Diez formas de romper la app, y la pantalla de cada una |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/check-dark.svg"><img src="docs/img/icons/check-light.svg" alt="" width="26" align="absmiddle"></picture> Cómo se controló

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/es/contrast-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/es/contrast-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/es/contrast-dark.svg">
  <img src="docs/img/es/contrast-light.svg" alt="Contraste de cada par de texto y fondo. En la primera paleta de la IA, 7 de 11 quedan debajo de 4,5 a 1. En la de la app cumplen los 30, y el más bajo tiene 4,58" width="100%">
</picture>

- **Colores.** La primera paleta de la IA vino con la frase «todos los pares cumplen WCAG AA», y 7 de sus 11 pares no cumplían. Desde entonces los mide [un script](extra-05-sistema-ia/scripts/contraste.py). Cubre los 30 pares de texto del dibujo y 6 de bordes y foco, y corre con cada cambio. ([El registro](extra-05-sistema-ia/registro-de-prompts.md) cuenta 6 fallas: se le pasó el texto gris sobre el fondo oscuro).
- **Respuestas.** Cada una se comparó con el prospecto. Así volvieron advertencias que se habían perdido al acortarlas, como la de los mayores de 65. [La lista](ux-08-prototipo/README.md).
- **Pantallas.** 889 textos en 92 pantallas, el más bajo con 5,05 a 1, y 279 elementos para tocar. [La auditoría](ux-10-accesibilidad/auditoria.md).
- **Uso.** Tres sesiones simuladas. Ninguno de los tres perfiles inventados pudo averiguar cuándo ir al médico, porque faltaban esas respuestas. Se agregaron. [Los hallazgos](ux-09-prueba-usabilidad/hallazgos.md).

<details>
<summary><b>De dónde salen las respuestas en pantalla</b></summary>

Todas las pantallas usan un remedio real de Argentina: ibuprofeno 400 mg, con el prospecto de **Ibupirac comprimidos** (Pfizer, venta libre). El texto es el que aprobó la [Disposición ANMAT 373/2024](https://boletin.anmat.gob.ar/enero_2024/Dispo_0373-24.pdf), en las páginas 7 a 9 del PDF. El servidor de ANMAT no siempre contesta, y Pfizer publica [el prospecto de los mismos comprimidos](https://labeling.pfizer.com/ShowLabeling.aspx?id=3730). Las respuestas se compararon con esa copia el 27 de diciembre de 2026.

En pantalla el título es «Ibuprofeno 400 mg» y la marca va chica debajo, como en la caja. El prospecto no habla de qué hacer si te olvidás una toma ni de si da sueño, así que la app lo dice y te manda a consultar.

Al principio el diseño usaba un prospecto de España. Se cambió después de entregar las tareas, y las carpetas dicen dónde.

</details>

<details>
<summary><b>De dónde va a salir el texto en la app</b></summary>

La primera versión va a tener 20 o 30 remedios, con el prospecto cargado y las respuestas revisadas a mano. En el resto va a mostrar el prospecto original entero, sin explicación de IA, y lo va a decir.

Leer cualquier código y explicarlo en el momento se descartó. El PDF de Ibupirac, por ejemplo, no deja copiar el texto, y si al leerlo como imagen un 6 pasa por un 8, cambia la dosis.

Antes de programar hay que escanear 10 cajas reales, y anotar a dónde lleva cada código y si ese prospecto es para el paciente o para el profesional.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Límites

- Todavía no hay app. El prototipo tiene un solo prospecto, la cámara y la voz están simuladas, y el botón para llamar no llama.
- Ninguna persona real lo probó. Las entrevistas, las personas y las sesiones de prueba son simuladas, y lo dicen. El objetivo, que 4 de cada 5 personas respondan tres preguntas sobre su remedio en menos de 2 minutos, no está medido.
- Las respuestas son resúmenes. «¿Puedo tomarlo?» no nombra a los menores de 12 años, la deshidratación grave ni las enfermedades del intestino, que están en el párrafo que abre. Del embarazo nombra los meses 7 a 9, y el prospecto tampoco lo recomienda en los anteriores.
- El número del Centro Nacional de Intoxicaciones sale del Ministerio de Salud, y hay que confirmarlo antes de publicar una app que lo use.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/questions-dark.svg"><img src="docs/img/icons/questions-light.svg" alt="" width="26" align="absmiddle"></picture> Preguntas

<details>
<summary><b>¿Por qué no es un chat?</b></summary>

Se dibujaron tres modelos. Un chat arranca en blanco e invita a preguntar lo que el prospecto no responde. Un agente convertía «mientras los síntomas persistan» en un aviso cada 6 horas, y eso lo decide un médico. Las respuestas guiadas muestran qué se puede preguntar, ponen la dosis primero y siempre tienen un párrafo para comparar. [Los tres, lado a lado](ux-07-superficie-ia/README.md).

</details>

<details>
<summary><b>¿Qué hizo la IA y qué hiciste vos?</b></summary>

Un asistente de IA resumió la investigación, armó la mayoría de las pantallas y los componentes en Figma y escribió la primera versión de las respuestas. El agente de Figma dibujó dos wireframes y criticó las pantallas terminadas. Yo elegí entre las opciones, comparé cada afirmación con su fuente y decidí qué no tiene que hacer nunca la app: diagnosticar, cambiar una dosis o recordarte una toma. [Qué se aceptó y qué no](ux-06-alta-fidelidad/ia/registro-ia.md).

</details>

<details>
<summary><b>¿Dónde va a estar la app?</b></summary>

En un repositorio aparte, cuando se haga. Este guarda el diseño, y las carpetas quedan donde están porque las tareas entregadas las enlazan.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contribuir

Si una respuesta dice algo que el prospecto no dice, [abrí un issue](https://github.com/wolkowyski/farmakon-ux/issues) con la pantalla y la frase: es lo más útil que podés avisar. Para cambiar un color, editá [`tokens.md`](ux-05-sistema-de-diseno/tokens.md) y corré el script de contraste, que falla si un par no llega a su mínimo. Los dos scripts usan solo Python, y corren en Windows y en Linux con cada cambio.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> Licencia

De Braian Wolkowyski, estudiante de Ingeniería en Sistemas de Información en la UTN Facultad Regional Resistencia, Argentina. Todavía no tiene licencia: se puede leer y enlazar, y para lo demás, preguntame.

El prospecto es de Pfizer y lo aprobó ANMAT. Las reseñas de `ux-02-investigacion` son de quienes las escribieron en Google Play. El panel de `extra-03-orden` es un archivo que FlyRank dio para el ejercicio. [Fraunces](https://github.com/undercasetype/Fraunces) y [Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next) tienen la licencia SIL Open Font License.
