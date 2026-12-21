# Mapa de la app

Opción elegida: **A · Escanear primero**. El inicio es un botón grande para escanear y, debajo, la lista de remedios guardados. Ajustes queda como un ícono arriba.

```mermaid
flowchart TD
    A[Abrir Fármakon] --> P[Primer uso<br/>solo la primera vez]
    A --> I[Inicio]
    P --> I
    I --> E[Escanear]
    I --> L[Mis remedios]
    I --> AJ[Ajustes]
    E --> R[Remedio]
    L --> R
```

## Inventario: 26 pantallas en 6 grupos

| Grupo | Pantallas | Por qué van juntas |
| --- | --- | --- |
| P · Primer uso | P1 Bienvenida, P2 Aviso: no es consejo médico, P3 Tamaño de letra y voz, P4 ¿Para vos o cuidás a alguien?, P5 Permiso de cámara | Se ven una sola vez y dejan todo listo antes de escanear |
| E · Escanear | E1 Cámara con guía, E2 ¿Es este remedio? (ficha que carga), E3 Elegir la presentación de la caja, E4 Buscar por nombre | Todas las formas de llegar a un prospecto |
| R · Remedio | R1 Respuestas por pregunta, R2 Respuesta con su párrafo citado, R3 Prospecto original, R4 Escuchar, R5 Guardar y elegir para quién | Todo lo que explica un solo remedio, ordenado por preguntas |
| L · Mis remedios | L1 Lista, L2 Lista vacía, L3 Personas que cuido, L4 Quitar con deshacer | Lo que ya se guardó; se abre sin conexión |
| A · Ayuda y ajustes | A1 Ajustes, A2 Cómo funciona, A3 Aviso legal | Se visitan poco y quedan a un toque |
| X · Cuando algo sale mal | X1 El código no se lee, X2 La caja no tiene código, X3 Sin conexión, X4 No se encontró el prospecto, X5 Fármakon no está segura | Aparecen donde ocurre el problema, no en un menú |

## Opciones descartadas

- **B · Tres pestañas:** patrón conocido, pero con letra grande la barra ocupa lugar fijo y tres opciones compiten todo el tiempo con escanear.
- **C · Por persona:** separa bien los remedios de cada uno, pero suma un paso a la mayoría, que solo se cuida a sí misma.
