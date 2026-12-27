"""Mide el contraste WCAG de los tokens de color y guarda contraste-resultados.json al lado de este archivo.

Los colores salen de ux-05-sistema-de-diseno/tokens.md. Termina con error si algún par no llega a su mínimo."""
import json
import re
import sys
from pathlib import Path

RESULTADOS = Path(__file__).with_name('contraste-resultados.json')
TOKENS = Path(__file__).parents[2] / 'ux-05-sistema-de-diseno' / 'tokens.md'

# (texto, fondo, mínimo, uso)
PARES = [
    ('texto/principal', 'fondo', 4.5, 'Texto principal sobre fondo'),
    ('texto/principal', 'superficie', 4.5, 'Texto principal sobre superficie'),
    ('texto/secundario', 'fondo', 4.5, 'Texto secundario sobre fondo'),
    ('texto/secundario', 'superficie', 4.5, 'Texto secundario sobre superficie'),
    ('texto/secundario', 'superficie-sutil', 4.5, 'Texto secundario sobre superficie sutil'),
    ('texto/deshabilitado', 'accion/deshabilitada', 4.5, 'Texto deshabilitado sobre botón deshabilitado'),
    ('texto/deshabilitado', 'fondo', 4.5, 'Texto deshabilitado sobre fondo'),
    ('texto/sobre-accion', 'accion/principal', 4.5, 'Texto del botón principal'),
    ('texto/sobre-accion', 'accion/presionada', 4.5, 'Texto del botón presionado'),
    ('texto/sobre-acento-suave', 'acento/suave', 4.5, 'Texto sobre ámbar suave'),
    ('texto/sobre-acento', 'acento/base', 4.5, 'Texto sobre ámbar fuerte'),
    ('estado/error', 'superficie', 4.5, 'Texto de error sobre superficie'),
    ('estado/error', 'estado/error-suave', 4.5, 'Texto de error sobre fondo de error'),
    ('estado/exito', 'superficie', 4.5, 'Texto de éxito sobre superficie'),
    ('estado/exito', 'estado/exito-suave', 4.5, 'Texto de éxito sobre fondo de éxito'),
    ('borde/fuerte', 'superficie', 3, 'Borde de campo sobre superficie'),
    ('foco', 'fondo', 3, 'Anillo de foco sobre fondo'),
    ('accion/principal', 'superficie', 3, 'Contorno del segmento actual de la barra de progreso (borde) sobre superficie'),
]

# Paleta genérica que devolvió la IA con el primer prompt (ver registro-de-prompts.md)
PALETA_V1 = {
    'bg': '#FFFFFF',
    'text': '#111827',
    'muted': '#9CA3AF',
    'primary': '#2563EB',
    'onprimary': '#FFFFFF',
    'accent': '#F59E0B',
    'danger': '#EF4444',
    'success': '#22C55E',
    'dbg': '#0F172A',
    'dtext': '#F1F5F9',
    'dprimary': '#3B82F6',
    'dmuted': '#64748B',
}

PARES_V1 = [
    ('text', 'bg'),
    ('muted', 'bg'),
    ('onprimary', 'primary'),
    ('accent', 'bg'),
    ('onprimary', 'accent'),
    ('danger', 'bg'),
    ('success', 'bg'),
    ('dtext', 'dbg'),
    ('dprimary', 'dbg'),
    ('dmuted', 'dbg'),
    ('onprimary', 'dprimary'),
]


def leer_tokens():
    """Los colores de la tabla de tokens.md: {tema: {token: color}}."""
    filas = re.findall(r'^\| `color/(\S+)` \|.*?`(#\w{6})`.*?`(#\w{6})` \|$', TOKENS.read_text(encoding='utf-8'), re.M)
    return {
        'Claro': {token: claro.lower() for token, claro, _ in filas},
        'Oscuro': {token: oscuro.lower() for token, _, oscuro in filas},
    }


def canal_lineal(valor):
    c = valor / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminancia(color):
    color = color.lstrip('#')
    r, g, b = (canal_lineal(int(color[i:i + 2], 16)) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    oscura, clara = sorted((luminancia(a), luminancia(b)))
    return (clara + 0.05) / (oscura + 0.05)


def medir_tokens(temas):
    filas = []
    for tema, tokens in temas.items():
        for texto, fondo, minimo, uso in PARES:
            ratio = contraste(tokens[texto], tokens[fondo])
            filas.append({
                'tema': tema,
                'uso': uso,
                'texto': tokens[texto],
                'fondo': tokens[fondo],
                'ratio': round(ratio, 2),
                'minimo': minimo,
                'ok': ratio >= minimo,
            })
    return filas


def main():
    temas = leer_tokens()
    filas = medir_tokens(temas)
    with RESULTADOS.open('w', encoding='utf-8') as archivo:
        json.dump(filas, archivo, ensure_ascii=False, indent=1)

    # Solo informativo: el relleno ámbar del segmento, sin su borde
    relleno = round(contraste(temas['Claro']['acento/base'], temas['Claro']['superficie']), 2)
    print('Relleno ambar del segmento sobre superficie clara (sin borde):', relleno)
    for fila in filas:
        print(fila['tema'], fila['uso'], fila['ratio'], 'OK' if fila['ok'] else 'FALLA')

    print('--v1')
    for texto, fondo in PARES_V1:
        print(texto, fondo, round(contraste(PALETA_V1[texto], PALETA_V1[fondo]), 2))

    if not all(fila['ok'] for fila in filas):
        sys.exit('Hay pares que no llegan al mínimo.')


if __name__ == '__main__':
    main()
