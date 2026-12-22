# Semana 4 · Extra 2 · Recorte "Kill Your Darlings"

## Qué pedía

Nueva condición: el programador tiene la mitad del tiempo que se pensaba. Hay que sacar el 40% de los elementos de la interfaz sin romper lo que la persona vino a hacer, y justificar cada corte por escrito. Se entrega una V1.0 (recortada) al lado de la V2.0 (soñada) y un registro de cambios con qué se sacó y por qué era seguro sacarlo.

**Cómo se evaluaba:** la consigna no trae criterios aparte. Lo que pide es que lo central siga funcionando y que cada corte tenga su razón escrita.

## Qué hice

![V1.0 al lado de V2.0](img/v1-al-lado-de-v2.png)

Todo está en la sección *Recorte · Extra 2* de la página *Research, IA & Flows, Wireframes* del [archivo de Figma](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=84-5902). FlyRank traía un flujo de compras de supermercado como ejemplo; las respuestas del foro aceptan trabajar sobre otro flujo, así que usé el flujo principal de Fármakon.

- **[V2.0 soñada](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=84-5903):** escanear la caja y saber la dosis, con todo lo que fuimos queriendo en las tareas anteriores: recordatorios, compartir con la familia, comparar cajas, historial. Son cuatro pantallas y 40 elementos, cada uno con un código (I = Inicio, C = Cámara, X = Índice, R = Respuesta).
- **[V1.0 recortada al lado de la V2.0](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=84-6446):** quedan 23 de 40 elementos, se saca el 42%. Siguen las cuatro pantallas, así el flujo que se eligió en UX-07 no cambia.
- **[Registro de cambios](https://www.figma.com/design/OXyT5jvDEa2y368cwPCgvy?node-id=84-6665)** ([texto](registro-de-cambios.md)): los 17 elementos que se sacaron, con la razón y la respuesta de las entrevistas simuladas que se tuvo en cuenta; lo que no se toca y qué vuelve primero en la V2.

![Registro de cambios](img/registro-de-cambios.png)

## Decisiones

- **Recortar con las reglas de las personas (K2):** cada elemento pasó por las reglas del Extra 1: lectura (Elsa), voz y confianza (Néstor), velocidad y cita (Paula). Se descartaron *K1 · El camino más corto* (deja 20 de 40, pero Paula pierde la pregunta de mezclar remedios, la que más le importa) y *K3 · Una pantalla menos* (fusiona el índice con la respuesta: ahorra más trabajo, pero deshace el "índice primero" de UX-07).

![Versión soñada](img/v2-sonada.png)

![K1 · El camino más corto](img/k1-camino-corto.png)

![K2 · Lo que piden las tres personas](img/k2-tres-personas.png)

![K3 · Una pantalla menos](img/k3-una-pantalla-menos.png)

- **Lo social y los recordatorios se van enteros, no a medias:** compartir aparecía en tres pantallas (I7, X12, R11) y los recordatorios en tres (I6, R10, I10). Sacar una función completa ahorra más trabajo que sacar botones sueltos, y es más fácil de devolver en la V2.
- **El aviso de que manda el médico (R8) no se recorta:** es lo que hace que una app de prospectos no se tome como consejo médico.
- **Qué pasó después con la V1.0:** la linterna (C3) está en la cámara, con su palabra. El tamaño de letra (I8) pasó del Inicio a Ajustes. "Anterior" (R7) quedó afuera, porque desde cualquier respuesta se vuelve al índice.

## Claves de la tarea

- Con códigos por elemento, el recorte se puede contar (17 de 40) y cada corte se puede rastrear en el registro.
- Varios cortes no se sienten como pérdidas porque otra cosa ya cubría la misma necesidad: la guía del visor reemplaza la ayuda, guardar pasa a la ficha "¿Es este remedio?", antes del índice y la voz queda en cada respuesta.

## Entrega

- Entregada en FlyRank el 21 de diciembre de 2026, con dos links: la sección *Recorte · Extra 2* en Figma y esta carpeta.
- La nota de la entrega aclara que se usó el flujo de Fármakon en vez del ejemplo de supermercado y resume el recorte.
