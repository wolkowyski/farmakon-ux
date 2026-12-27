<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/logo-dark.svg"><img src="docs/img/logo-light.svg" alt="Fármakon, next to a capsule with one amber half and one dark half that opens and closes" width="380"></picture>

# Fármakon

**The leaflet of your medicine, in plain words.**

The design of a phone app for older people and for whoever looks after them. You scan the box, you ask, and each answer shows the paragraph of the official leaflet it comes from.<br><b><a href="https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1">Open the prototype</a></b>, which runs in the browser without an account, or read the <a href="https://farmakon-case-study.vercel.app">case study</a>. The app itself has not been built yet.

<a href="#on-windows"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-windows-dark.svg"><img src="docs/img/en/download-windows-light.svg" alt="Try it on Windows" height="46"></picture></a>
<a href="#on-linux-and-macos"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/en/download-linux-dark.svg"><img src="docs/img/en/download-linux-light.svg" alt="Try it on Linux" height="46"></picture></a>

<a href="https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1"><img src="https://img.shields.io/badge/prototype-Figma-1A1A1A?style=flat-square" alt="prototype: Figma"></a>
<a href="https://farmakon-case-study.vercel.app"><img src="https://img.shields.io/badge/case%20study-Vercel-1A1A1A?style=flat-square" alt="case study: Vercel"></a>
<a href="https://github.com/wolkowyski/farmakon-ux/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/wolkowyski/farmakon-ux/ci.yml?branch=main&style=flat-square&label=links%20and%20contrast" alt="CI"></a>
<img src="https://img.shields.io/badge/FlyRank%20UI%2FUX%20track-capstone%20accepted-8A5A00?style=flat-square" alt="FlyRank UI/UX track: capstone accepted">

<img src="https://img.shields.io/badge/Figma-57534C?style=flat-square&logo=figma&logoColor=white" alt="Figma">
<img src="https://img.shields.io/badge/Fraunces%20and%20Atkinson%20Hyperlegible-57534C?style=flat-square" alt="Fraunces and Atkinson Hyperlegible">
<img src="https://img.shields.io/badge/Python-57534C?style=flat-square&logo=python&logoColor=white" alt="Python">

**English** · [Español](README.es.md)

[The problem](#-the-problem) &nbsp;·&nbsp;
[What it does](#-what-it-does) &nbsp;·&nbsp;
[Try it](#-try-it) &nbsp;·&nbsp;
[Features](#-features) &nbsp;·&nbsp;
[How it was designed](#-how-it-was-designed) &nbsp;·&nbsp;
[How it was checked](#-how-it-was-checked) &nbsp;·&nbsp;
[Limits](#-limits) &nbsp;·&nbsp;
[Questions](#-questions)

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/en/tour-phone.webp">
  <img src="docs/img/en/tour.webp" alt="The prototype in use: the box is scanned, the card asks if it is this medicine, it is saved for me, and then the dose is opened, with the paragraph of the leaflet it comes from" width="100%">
</picture>

<sub>Recorded from the Figma prototype. The circle marks each tap, and the waits are shortened. The app is in Spanish.</sub>

</div>

> [!IMPORTANT]
> Fármakon does not replace a doctor or a pharmacist. It explains what the leaflet of one medicine says. It does not compare your medicines with each other and it does not change a dose: for that, it tells you to ask.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/problem-dark.svg"><img src="docs/img/icons/problem-light.svg" alt="" width="26" align="absmiddle"></picture> The problem

| <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="36" align="absmiddle"></picture><br>The dose gets lost | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/report-dark.svg"><img src="docs/img/icons/report-light.svg" alt="" width="36" align="absmiddle"></picture><br>Small print, hard words | <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/packages-dark.svg"><img src="docs/img/icons/packages-light.svg" alt="" width="36" align="absmiddle"></picture><br>Several at once |
|:---:|:---:|:---:|
| [A study by ANMAT](ux-02-investigacion/fuentes/articulos.md), Argentina's medicines agency, gave a children's paracetamol leaflet to 20 women who look after children. None of them understood the dose. | Of the people who skip the leaflet in [a survey in Spain](ux-02-investigacion/fuentes/articulos.md), 37% say it is hard to understand and 18% that the print is too small. | In [a health plan in Córdoba](ux-02-investigacion/fuentes/articulos.md), 18% of the members over 64 take five or more medicines. Often someone else helps. |

Since May 2026, [a rule in Argentina](https://www.argentina.gob.ar/noticias/actualizacion-del-sistema-de-identificacion-digital-en-envases-de-especialidades) asks for a code on the box of every medicine that opens the official leaflet, and it arrives as the old boxes run out. The leaflet reaches the phone with the same words it has on paper. This design starts there.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/what-dark.svg"><img src="docs/img/icons/what-light.svg" alt="" width="26" align="absmiddle"></picture> What it does

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/source-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/source-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/source-dark.svg">
  <img src="docs/img/en/source-light.svg" alt="Each sentence of the answer about the dose, joined to the sentence of the leaflet it comes from. About a missed dose the leaflet says nothing, and the app says so" width="100%">
</picture>

The leaflet is sorted into six questions: whether you can take it, how much and how often, what to do about a missed dose, what not to mix it with, which effects to watch for and when to see a doctor. Each answer is short, says that an AI explained it, and has a button that opens the original paragraph, unchanged. When the leaflet has nothing on a question, the app says that and sends you to your pharmacist. The sentences above are translated.

The dose makes the difference: that is the motto of the app, and its name. In Greek, *phármakon* meant both remedy and poison, and the dose decides which one it is. The two halves of the capsule are those two.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/install-dark.svg"><img src="docs/img/icons/install-light.svg" alt="" width="26" align="absmiddle"></picture> Try it

The prototype needs nothing but a browser. The repository adds the work behind each screen, and two scripts that check it.

### On Windows

1. Open [the prototype](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1) in any browser. The panel on the left has the five flows, and the `R` key starts again.
2. To measure the colors and check the links, with [Git](https://git-scm.com) and [Python](https://www.python.org) 3:

```powershell
git clone https://github.com/wolkowyski/farmakon-ux.git
cd farmakon-ux
py extra-05-sistema-ia/scripts/contraste.py
py tools/check_links.py
```

### On Linux and macOS

1. Open [the prototype](https://www.figma.com/proto/OXyT5jvDEa2y368cwPCgvy/?page-id=1%3A2&node-id=59-5922&starting-point-node-id=59%3A5922&scaling=scale-down&show-proto-sidebar=1), the same as on Windows.
2. To measure the colors and check the links:

```bash
git clone https://github.com/wolkowyski/farmakon-ux.git
cd farmakon-ux
python3 extra-05-sistema-ia/scripts/contraste.py
python3 tools/check_links.py
```

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/features-dark.svg"><img src="docs/img/icons/features-light.svg" alt="" width="26" align="absmiddle"></picture> Features

### What if the leaflet does not say?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/en/voice-phone.webp">
  <img src="docs/img/en/voice.webp" alt="Someone asks out loud if ibuprofen makes you sleepy. The app shows what it heard and which medicine it will look in. The answer is that it is not in the leaflet, with a link to the whole text" width="100%">
</picture>

You can ask your own question, out loud or in writing. Before looking, the app shows what it heard and in which medicine it will look. If the answer is not there, it says so in red, sends you to your pharmacist and offers the whole leaflet. A chat would have to answer something, and that is the main reason this is not one.

### Can I take it? And if I took too much?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/en/answers-phone.webp">
  <img src="docs/img/en/answers.webp" alt="Three answers. Can I take it: no, with heart, liver, kidney, stomach ulcer, aspirin allergy or clotting problems, or in months 7 to 9 of pregnancy, and ask with high blood pressure. What not to mix: blood thinners and anti-inflammatories. I took too much: call now or go to the emergency room" width="100%">
</picture>

Who should not take a medicine is a list, so you can go through it one point at a time. "I took too much" is a red button at the top of every medicine, and it leads to a single action: calling the national poison center.

### And without internet?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/en/offline-phone.webp">
  <img src="docs/img/en/offline.webp" alt="Without a connection, the saved medicine opens with its dose and its paragraph. Someone reports that the answer does not match, and the app replaces the explanation with the original text" width="100%">
</picture>

What you saved still opens. Scanning and asking turn off and say why. If an answer does not match its paragraph, you report it and the app replaces it with the leaflet's own words. The first button on that sheet is for whoever opened it because they feel unwell, and leads to when to see a doctor.

### What if I can hardly read small print?

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/big-letters-phone.webp">
  <img src="docs/img/big-letters.webp" alt="Four screens with the letters at 200%: home, the card of the medicine, the questions and the dose" width="100%">
</picture>

The text starts at 18 px, nothing goes under 15, and the screens are drawn again for letters at 200%. The typeface, Atkinson Hyperlegible, was made for low vision. Every answer can be read aloud, slower or once more, and everything you tap is at least 48 px.

### And also

<table><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/folder-dark.svg"><img src="docs/img/icons/folder-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Search&nbsp;by&nbsp;name</b></td><td>For a box without a code. You write or say the name, and then choose the one in your hand.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/activity-dark.svg"><img src="docs/img/icons/activity-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>For&nbsp;someone&nbsp;else</b></td><td>Each medicine says who it is for, and the ones of each person are together.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/clean-dark.svg"><img src="docs/img/icons/clean-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Undo</b></td><td>Removing a medicine asks nothing. The notice with "Undo" stays until you leave.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/notes-dark.svg"><img src="docs/img/icons/notes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Date&nbsp;of&nbsp;the&nbsp;leaflet</b></td><td>It is under the name. If the leaflet changes, the question to read again is marked.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/shield-dark.svg"><img src="docs/img/icons/shield-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>No&nbsp;account</b></td><td>The design keeps your medicines only on the phone, and the voice is not stored.</td></tr><tr><td><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/themes-dark.svg"><img src="docs/img/icons/themes-light.svg" alt="" width="22" align="absmiddle"></picture> &nbsp;<b>Dark&nbsp;theme</b></td><td>It follows the phone. Amber means the same in both: what the leaflet says.</td></tr></table>

<picture>
  <source media="(max-width: 600px)" srcset="docs/img/dark-phone.webp">
  <img src="docs/img/dark.webp" alt="Six screens in the dark theme: home, the questions, the dose, the paragraph, the card of the medicine and the settings" width="100%">
</picture>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/how-dark.svg"><img src="docs/img/icons/how-light.svg" alt="" width="26" align="absmiddle"></picture> How it was designed

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/path-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/path-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/path-dark.svg">
  <img src="docs/img/en/path-light.svg" alt="Six steps, from research to hand-off. Under the first four, what I corrected in the AI's work: 9 claims, 9 made-up traits, 4 hidden answers and 7 color pairs" width="100%">
</picture>

This is my work for the UI/UX Design track of the FlyRank AI internship: 18 assignments and a capstone, accepted on December 26, 2026. An AI assistant drafted and built a good part of it, and each folder has what the assignment asked for, what I did, what I threw away and why. Everything else is in the [Figma file](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy), including the options that lost. The folders are in Spanish.

| Task | What is inside |
|---|---|
| [UX‑01](ux-01-inicio/) | The idea in five sentences, and how to tell if it works |
| [UX‑02](ux-02-investigacion/) | 5 studies, 3 products and 30 real reviews, with every claim of the AI checked |
| [UX‑03](ux-03-flujos/) | Two kinds of user, a map of 26 screens and 3 flows |
| [UX‑04](ux-04-wireframes/) | 15 rough screens, and the AI's version next to mine |
| [UX‑05](ux-05-sistema-de-diseno/) | Colors, type and components, in light and dark |
| [UX‑06](ux-06-alta-fidelidad/) | 21 finished screens, with their empty, loading and error states |
| [UX‑07](ux-07-superficie-ia/) | Why guided answers and no chat, and what happens when the AI fails |
| [UX‑08](ux-08-prototipo/) | The prototype: 5 flows, 54 screens and 17 sheets |
| [UX‑09](ux-09-prueba-usabilidad/) | The test plan, 3 simulated sessions, 7 findings and 3 fixes |
| [UX‑10](ux-10-accesibilidad/) | Contrast, tap size, focus and forms |
| [UX‑11](ux-11-caso-de-estudio/) | How the case study was put together |
| [UX‑12](ux-12-handoff/) | What a developer needs: notes, states, screen reader and 21 icons |
| [Extra 1](extra-01-personas/) | Three personas and an emotional map, from simulated interviews |
| [Extra 2](extra-02-recorte/) | Taking out 17 of 40 elements, each with its reason |
| [Extra 3](extra-03-orden/) | Tidying up a Figma file that is not mine, with 25,966 layers |
| [Extra 4](extra-04-matriz/) | 88 variants of three components, and what to call them in code |
| [Extra 5](extra-05-sistema-ia/) | The design system with an AI: every prompt, and what came back wrong |
| [Extra 6](extra-06-casos-limite/) | Ten ways to break the app, and the screen for each one |

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/check-dark.svg"><img src="docs/img/icons/check-light.svg" alt="" width="26" align="absmiddle"></picture> How it was checked

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/img/en/contrast-phone-dark.svg">
  <source media="(max-width: 600px)" srcset="docs/img/en/contrast-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/en/contrast-dark.svg">
  <img src="docs/img/en/contrast-light.svg" alt="Contrast of every pair of text and background. In the AI's first palette, 7 of 11 are under 4.5 to 1. In the app's, the 30 pass, and the lowest is 4.58" width="100%">
</picture>

- **Colors.** The AI's first palette came with the sentence "all pairs meet WCAG AA", and 7 of its 11 pairs did not. Since then [a script](extra-05-sistema-ia/scripts/contraste.py) measures them. It covers the 30 pairs of text in the drawing and 6 of borders and focus, and it runs on every change. ([The log](extra-05-sistema-ia/registro-de-prompts.md) counts 6 failures: it missed the gray text on the dark background.)
- **Answers.** Each one was compared with the leaflet. That brought back warnings that had been lost when shortening them, such as the one for people over 65. [The list](ux-08-prototipo/README.md).
- **Screens.** 889 texts on 92 screens, the lowest at 5.05 to 1, and 279 things to tap. [The audit](ux-10-accesibilidad/auditoria.md).
- **Use.** Three simulated sessions. None of the three invented profiles could find out when to see a doctor, because those answers were missing. They were added. [The findings](ux-09-prueba-usabilidad/hallazgos.md).

<details>
<summary><b>Where the answers on screen come from</b></summary>

All the screens use a real medicine from Argentina: ibuprofen 400 mg, with the leaflet of **Ibupirac tablets** (Pfizer, sold without a prescription). The text is the one approved by [ANMAT's Disposition 373/2024](https://boletin.anmat.gob.ar/enero_2024/Dispo_0373-24.pdf), on pages 7 to 9 of the PDF. ANMAT's server does not always answer, and Pfizer publishes [the leaflet of the same tablets](https://labeling.pfizer.com/ShowLabeling.aspx?id=3730). The answers were compared with that copy on December 27, 2026.

On screen the title is "Ibuprofeno 400 mg" and the brand goes small underneath, as on the box. The leaflet says nothing about a missed dose or about feeling sleepy, so the app says that and sends you to ask.

The first version used a leaflet from Spain. It was changed after the assignments were delivered, and the folders say where.

</details>

<details>
<summary><b>Where the text will come from in the app</b></summary>

The first version will have 20 or 30 medicines, with the leaflet loaded and the answers reviewed by hand. For the rest it will show the whole original leaflet, with no AI explanation, and say so.

Reading any code and explaining it on the spot was ruled out. The PDF of Ibupirac, for example, does not let you copy its text, and if a 6 is read as an 8 from a picture, the dose changes.

Before programming, 10 real boxes have to be scanned, to write down where each code leads and whether that leaflet is for the patient or for the professional.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/limits-dark.svg"><img src="docs/img/icons/limits-light.svg" alt="" width="26" align="absmiddle"></picture> Limits

- There is no app yet. The prototype has one leaflet, the camera and the voice are simulated, and the button to call does not call.
- No real person has tried it. The interviews, the personas and the test sessions are simulated, and say so. The goal, that 4 of 5 people answer three questions about their medicine in under 2 minutes, has not been measured.
- The answers are summaries. "Can I take it?" does not list children under 12, severe dehydration or bowel disease, which are in the paragraph it opens. About pregnancy it names months 7 to 9, and the leaflet also advises against the earlier ones.
- The number of the poison center comes from the Ministry of Health, and has to be confirmed before publishing an app with it.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/questions-dark.svg"><img src="docs/img/icons/questions-light.svg" alt="" width="26" align="absmiddle"></picture> Questions

<details>
<summary><b>Why isn't it a chat?</b></summary>

Three models were drawn. A chat starts empty and invites questions the leaflet does not answer. An agent turned "while the symptoms last" into a reminder every 6 hours, which is for a doctor to decide. The guided answers show what can be asked, put the dose first and always have a paragraph to compare with. [The three, side by side](ux-07-superficie-ia/README.md).

</details>

<details>
<summary><b>What did the AI do, and what did you do?</b></summary>

An AI assistant summarized the research, built most of the screens and components in Figma and wrote the first version of the answers. The agent of Figma drew two wireframes and reviewed the finished screens. I chose between the options, checked each claim against its source and decided what the app must never do: diagnose, change a dose or remind you of one. [What was accepted and what was not](ux-06-alta-fidelidad/ia/registro-ia.md).

</details>

<details>
<summary><b>Where will the app be?</b></summary>

In a repository of its own, when it is built. This one keeps the design, and the folders stay where they are because the assignments link to them.

</details>

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/dev-dark.svg"><img src="docs/img/icons/dev-light.svg" alt="" width="26" align="absmiddle"></picture> Contributing

If an answer says something the leaflet does not, [open an issue](https://github.com/wolkowyski/farmakon-ux/issues) with the screen and the sentence: it is the most useful thing you can report. To change a color, edit [`tokens.md`](ux-05-sistema-de-diseno/tokens.md) and run the contrast script, which fails if a pair is under its minimum. The two scripts need only Python, and run on Windows and Linux with every change.

## <picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/icons/license-dark.svg"><img src="docs/img/icons/license-light.svg" alt="" width="26" align="absmiddle"></picture> License

By Braian Wolkowyski, Information Systems Engineering student at UTN FRRe, Argentina. It has no license yet: you can read it and link to it, and for anything else, ask me.

The leaflet belongs to Pfizer and was approved by ANMAT. The reviews in `ux-02-investigacion` belong to the people who wrote them on Google Play. The dashboard in `extra-03-orden` is a file that FlyRank handed out for the exercise. [Fraunces](https://github.com/undercasetype/Fraunces) and [Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next) are under the SIL Open Font License.
