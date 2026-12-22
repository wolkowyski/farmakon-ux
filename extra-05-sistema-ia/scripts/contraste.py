"""Mide el contraste WCAG de los tokens de color y guarda contraste-resultados.json al lado de este archivo."""
import json
from pathlib import Path

RESULTADOS = Path(__file__).with_name('contraste-resultados.json')

CLARO = {
    'fondo': '#f7f5f0',
    'superficie': '#ffffff',
    'sutil': '#eeeae2',
    'principal': '#1a1a1a',
    'secundario': '#57534c',
    'sobre_accion': '#ffffff',
    'deshab': '#5f5a53',
    'sobre_acento_suave': '#1a1a1a',
    'accion': '#1a1a1a',
    'presionada': '#3a3630',
    'accion_deshab': '#e2ddd3',
    'borde_suave': '#d9d4ca',
    'borde_fuerte': '#807a70',
    'acento': '#f2b33d',
    'acento_suave': '#fbe9c2',
    'foco': '#1a1a1a',
    'error': '#b3261e',
    'error_suave': '#fbe4e1',
    'exito': '#1e7a46',
    'exito_suave': '#e3f1e6',
    'sobre_acento': '#1a1a1a',
}

OSCURO = {
    'fondo': '#141311',
    'superficie': '#1e1c19',
    'sutil': '#29261f',
    'principal': '#f2efe8',
    'secundario': '#b9b2a6',
    'sobre_accion': '#1a1a1a',
    'deshab': '#a19a8e',
    'sobre_acento_suave': '#f7e3b5',
    'accion': '#f2b33d',
    'presionada': '#f6c565',
    'accion_deshab': '#33302a',
    'borde_suave': '#3a3631',
    'borde_fuerte': '#8a8378',
    'acento': '#f2b33d',
    'acento_suave': '#3b3117',
    'foco': '#f2b33d',
    'error': '#ff8a80',
    'error_suave': '#3a1b18',
    'exito': '#7fd3a1',
    'exito_suave': '#173226',
    'sobre_acento': '#141311',
}

# (texto, fondo, mínimo, uso)
PARES = [
    ('principal', 'fondo', 4.5, 'Texto principal sobre fondo'),
    ('principal', 'superficie', 4.5, 'Texto principal sobre superficie'),
    ('secundario', 'fondo', 4.5, 'Texto secundario sobre fondo'),
    ('secundario', 'superficie', 4.5, 'Texto secundario sobre superficie'),
    ('secundario', 'sutil', 4.5, 'Texto secundario sobre superficie sutil'),
    ('deshab', 'accion_deshab', 4.5, 'Texto deshabilitado sobre botón deshabilitado'),
    ('deshab', 'fondo', 4.5, 'Texto deshabilitado sobre fondo'),
    ('sobre_accion', 'accion', 4.5, 'Texto del botón principal'),
    ('sobre_accion', 'presionada', 4.5, 'Texto del botón presionado'),
    ('sobre_acento_suave', 'acento_suave', 4.5, 'Texto sobre ámbar suave'),
    ('sobre_acento', 'acento', 4.5, 'Texto sobre ámbar fuerte'),
    ('error', 'superficie', 4.5, 'Texto de error sobre superficie'),
    ('error', 'error_suave', 4.5, 'Texto de error sobre fondo de error'),
    ('exito', 'superficie', 4.5, 'Texto de éxito sobre superficie'),
    ('exito', 'exito_suave', 4.5, 'Texto de éxito sobre fondo de éxito'),
    ('borde_fuerte', 'superficie', 3, 'Borde de campo sobre superficie'),
    ('foco', 'fondo', 3, 'Anillo de foco sobre fondo'),
    ('accion', 'superficie', 3, 'Contorno del segmento actual de la barra de progreso (borde) sobre superficie'),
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


def medir_tokens():
    filas = []
    for tema, tokens in (('Claro', CLARO), ('Oscuro', OSCURO)):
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
    filas = medir_tokens()
    with RESULTADOS.open('w', encoding='utf-8') as archivo:
        json.dump(filas, archivo, ensure_ascii=False, indent=1)

    # Solo informativo: el relleno ámbar del segmento, sin su borde
    relleno = round(contraste(CLARO['acento'], CLARO['superficie']), 2)
    print('Relleno ambar del segmento sobre superficie clara (sin borde):', relleno)
    for fila in filas:
        print(fila['tema'], fila['uso'], fila['ratio'], 'OK' if fila['ok'] else 'FALLA')

    print('--v1')
    for texto, fondo in PARES_V1:
        print(texto, fondo, round(contraste(PALETA_V1[texto], PALETA_V1[fondo]), 2))


if __name__ == '__main__':
    main()
