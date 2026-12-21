# Convención de nombres para código

En Figma los nombres van en español, como los ve el equipo. En código van en inglés, en minúscula y con guiones, siempre en el mismo orden:

```
componente-tipo-tamaño-estado
```

Ejemplos: `btn-primary-lg-pressed`, `input-search-voice-md-error`, `card-medicine-pressed`.

## Reglas

1. **El orden no cambia.** Primero el componente, después tipo, tamaño y estado. La Tarjeta no tiene tamaño, así que salta ese lugar.
2. **El estado de reposo no se escribe.** Normal y Vacío no llevan sufijo: `btn-primary-lg` es el botón principal grande sin tocar.
3. **Solo minúsculas y guiones.** Nada de mayúsculas, acentos ni guiones bajos. "Búsqueda con voz" pasa a `search-voice`.
4. **En React, cada eje es una propiedad.** `<Button variant="primary" size="lg" state="pressed" />` arma la clase `btn-primary-lg-pressed`.
5. **Un valor nuevo entra primero en la tabla.** Si aparece un tipo o estado nuevo, se suma acá con su nombre en código antes de diseñarlo.

## Tablas

| Componente | Eje | En Figma | En código |
|---|---|---|---|
| Botón (`btn`) | Tipo | Principal, Secundario, Texto, Peligro | `primary`, `secondary`, `text`, `danger` |
| | Tamaño | Grande (56), Mediano (48) | `lg`, `md` |
| | Estado | Normal, Presionado, Foco, Deshabilitado, Cargando | (no se escribe), `pressed`, `focus`, `disabled`, `loading` |
| Campo (`input`) | Tipo | Búsqueda, Búsqueda con voz, Texto | `search`, `search-voice`, `text` |
| | Tamaño | Grande (56), Mediano (48) | `lg`, `md` |
| | Estado | Vacío, Con texto, Foco, Error, Deshabilitado, Enviando | (no se escribe), `filled`, `focus`, `error`, `disabled`, `submitting` |
| Tarjeta (`card`) | Tipo | Respuesta, Duda, Error, Remedio | `answer`, `unsure`, `error`, `medicine` |
| | Estado | Normal, Presionada, Foco | (no se escribe), `pressed`, `focus` |
