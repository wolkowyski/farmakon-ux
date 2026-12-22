# Flujos

Versión en texto de los 3 flujos del Figma, al día con el flujo final de guardado (ficha "¿Es este remedio?" y Guardar antes de las respuestas) y sin la foto del prospecto, que salió en UX-10. Los números entre paréntesis remiten a las notas de cada flujo.

## Flujo 1 · Escanear la caja y entender la dosis

```mermaid
flowchart LR
    S([Inicio: toca Escanear la caja]) --> E1[E1 Cámara con guía]
    E1 --> D1{¿Se lee el código en 8 s? 1}
    D1 -- Sí --> E2[E2 · R5 ¿Es este remedio? Ficha que carga y se guarda 2 5]
    D1 -- No --> X1[X1 El código no se lee]
    X1 -- Busca por nombre --> E4[E4 Buscar por nombre]
    E1 -. La caja no tiene código .-> E4
    E4 -- Elige la presentación --> E2
    E2 --> D2{¿Cargó?}
    D2 -- No --> X4[X3 · X4 sigue en el flujo 3]
    D2 -- Sí --> R1[R1 Respuestas, se abre desde el Inicio 3]
    R1 --> D3{¿Le alcanza? 4}
    D3 -- Prefiere oírlo --> R4[R4 Escuchar]
    D3 -- Ver de dónde sale --> R2[R2 Párrafo citado]
    R2 -- Vuelve --> R1
    R4 -- Sigue --> L1
    D3 -- Sí --> L1[L1 Vuelve al Inicio]
    L1 --> F([Remedio guardado, se abre sin conexión])
```

1. **Ley de Postel:** acepta el código o el nombre. Si en 8 segundos no lee, ofrece buscar por nombre.
2. **Umbral de Doherty:** la ficha muestra lo que sabe desde el primer momento, con esqueleto de carga.
3. **Efecto de posición serial:** la dosis va primero porque es lo que menos se entiende (H1).
4. **Ley de Hick:** después de la respuesta hay solo dos caminos extra, Escuchar o Ver de dónde sale.
5. **Ley de Tesler:** la ficha ya trae el nombre y la presentación, y solo pregunta para quién si en el primer uso dijeron que cuidan a alguien.

## Flujo 2 · Primer uso

```mermaid
flowchart LR
    S([Abre Fármakon por primera vez]) --> P1[P1 Bienvenida]
    P1 --> P2[P2 Aviso: no es consejo médico 1]
    P2 --> D1{¿Sigue?}
    D1 -- No --> X0[Cierra la app, no se guarda nada]
    D1 -- Entendí --> P3[P3 Letra y voz, paso 1 de 3 2]
    P3 --> D2{¿Lee cómodo el ejemplo?}
    D2 -- No --> A1[Agranda la letra o activa la voz]
    A1 -- Prueba de nuevo --> D2
    D2 -- Sí --> P4[P4 ¿Para vos o cuidás a alguien? paso 2 de 3 3]
    P4 --> D3{¿Cuida a alguien? 4}
    D3 -- Sí --> L3[L3 Agregar persona]
    L3 --> P5
    D3 -- Es para mí --> P5[P5 Permiso de cámara, paso 3 de 3 5]
    P5 --> D4{¿Permite la cámara?}
    D4 -- No --> E4[E4 Buscar por nombre]
    D4 -- Sí --> F([Inicio listo para escanear 6])
```

1. **Paradoja del usuario activo:** el aviso es una pantalla de tres líneas con un solo botón.
2. **Ley de Postel:** la persona ve una dosis real con su letra y su voz antes de seguir.
3. **Efecto del gradiente de meta:** cada pantalla dice cuánto falta.
4. **Ley de Tesler:** se pregunta una sola vez si cuida a alguien. Si no cuida a nadie, la ficha no pregunta para quién es.
5. **Modelo mental:** antes del pedido del sistema se explica que la cámara solo lee el código de la caja.
6. **Efecto pico-final:** el primer uso termina con la persona lista para escanear o, sin cámara, para buscar su remedio por el nombre.

## Flujo 3 · Cuando algo sale mal

```mermaid
flowchart LR
    S([Abre un remedio desde E2 o L1]) --> D1{¿Hay conexión? 1}
    D1 -- No --> DS{¿Lo tiene guardado?}
    DS -- Sí --> G[Abre la copia guardada]
    DS -- No --> X3[X3 Sin conexión 6]
    X3 -- Reintentar --> S
    G -- Muestra lo guardado --> R1
    D1 -- Sí --> D2{¿Se encontró el prospecto?}
    D2 -- No --> X4[X4 Buscar por nombre o probar de nuevo 2]
    D2 -- Sí --> D3{¿Está segura de la respuesta? 3}
    D3 -- No --> X5[X5 No estoy segura: párrafo original]
    D3 -- Sí --> R1[R1 Respuestas]
    R1 --> F([Entiende su remedio])

    L0([Abre Mis remedios]) --> DL{¿Tiene remedios guardados?}
    DL -- No --> L2[L2 Lista vacía 4]
    L2 -- Escanear --> E1([Cámara E1])
    DL -- Sí --> L1[L1 Lista]
    L1 -- Quitar --> L4[L4 Quitado, con Deshacer 5]
    L4 --> DU{¿Toca Deshacer antes de salir?}
    DU -- Sí --> U[Vuelve a la lista como estaba]
    DU -- No --> B([Se borra del teléfono])
```

1. **Modelo mental:** sin conexión, lo guardado se abre igual, con aviso de que es la copia guardada (H3).
2. **Efecto pico-final:** cada error termina con una acción concreta.
3. **Sesgo cognitivo:** cuando la app duda, lo dice y muestra el párrafo original.
4. **Ley de Hick:** la lista vacía tiene una sola acción.
5. **Paradoja del usuario activo:** quitar no pide confirmación; queda un aviso con "Deshacer" hasta que la persona sale del Inicio.
6. **Umbral de Doherty:** Reintentar muestra enseguida que la app está intentando.
