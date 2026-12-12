#!/usr/bin/env python3
"""Gera a genealogia das linguagens do capítulo 4 (genealogia.svg e .png).

Adaptada do diagrama da Wikipédia sobre a história das linguagens de
programação, com as linguagens da tabela tbl-linguagens e as citadas no
texto (BCPL, B, Modula-2, Object Pascal e Objective-C).

Uso:  python3 genealogia.py
"""
import pathlib, subprocess, html

AQUI = pathlib.Path(__file__).resolve().parent

ANO0, ANO1 = 1954, 2019
TOPO, PX_ANO = 22, 17          # y do ano ANO0 e pixels por ano
LARG, ALT_BOX, FS = 1240, 36, 22
CW = FS * 0.60                  # largura aproximada de um caractere


def y(ano):
    return TOPO + (ano - ANO0) * PX_ANO


# nome: (ano, x do centro, tipo) — tipo: "c" (linha que levou ao C),
# "oo" (orientada a objetos), "" (demais)
L = {
    "FORTRAN":       (1957, 470, ""),
    "LISP":          (1958, 966, ""),
    "COBOL":         (1959, 672, ""),
    "ALGOL":         (1960, 193, "c"),
    "BASIC":         (1964, 378, ""),
    "PL/I":          (1964, 580, ""),
    "APL":           (1966, 1063, ""),
    "LOGO":          (1967, 1168, ""),
    "BCPL":          (1967, 277, "c"),
    "B":             (1969, 372, "c"),
    "Pascal":        (1970, 120, ""),
    "C":             (1972, 430, "c"),
    "Prolog":        (1972, 1159, ""),
    "Modula-2":      (1978, 82, ""),
    "Smalltalk":     (1980, 840, "oo"),
    "Ada":           (1983, 277, ""),
    "Objective-C":   (1984, 655, "oo"),
    "C++":           (1985, 470, "oo"),
    "Object Pascal": (1986, 205, "oo"),
    "Python":        (1991, 1063, "oo"),
    "Lua":           (1993, 82, ""),
    "PHP":           (1995, 252, ""),
    "Java":          (1995, 571, "oo"),
    "JavaScript":    (1995, 966, "oo"),
    "C#":            (2000, 437, "oo"),
    "Rust":          (2015, 521, ""),
}

# origem -> destino (influência)
A = [
    ("FORTRAN", "ALGOL"), ("FORTRAN", "BASIC"), ("FORTRAN", "PL/I"), ("COBOL", "PL/I"),
    ("ALGOL", "BCPL"), ("BCPL", "B"), ("B", "C"), ("ALGOL", "Pascal"),
    ("LISP", "LOGO"), ("LISP", "Smalltalk"), ("LISP", "JavaScript"),
    ("Pascal", "Modula-2"), ("Pascal", "Object Pascal"), ("Pascal", "Ada"),
    ("Modula-2", "Lua"),
    ("C", "C++"), ("C", "Objective-C"), ("C", "PHP"), ("C", "Python"),
    ("Smalltalk", "Objective-C"), ("Smalltalk", "Java"),
    ("APL", "Python"), ("Ada", "C++"),
    ("C++", "Java"), ("C++", "C#"), ("C++", "Rust"), ("Java", "C#"),
    ("Java", "JavaScript"), ("Object Pascal", "C#"),
]

COR = {
    "":   ("#f2f2f2", "#333333", "#111111"),   # fundo, borda, texto
    "oo": ("#eef7fc", "#333333", "#0b2a8a"),
    "c":  ("#f2f2f2", "#d00000", "#d00000"),
}
SETA = "#b02a10"


def larg(nome):
    return len(nome) * CW + 34


def borda(nome, dx, dy):
    """Ponto da borda da caixa de `nome` na direção (dx, dy) a partir do centro."""
    ano, x, _ = L[nome]
    w, h = larg(nome) / 2, ALT_BOX / 2
    t = min(w / abs(dx) if dx else 1e9, h / abs(dy) if dy else 1e9)
    return x + dx * t, y(ano) + dy * t


s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {LARG} {y(ANO1) + 10}" '
     f'width="{LARG}" height="{y(ANO1) + 10}" font-family="DejaVu Sans, sans-serif">',
     f'<defs><marker id="m" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="13" '
     f'markerHeight="13" markerUnits="userSpaceOnUse" orient="auto">'
     f'<path d="M0,0 L10,5 L0,10 z" fill="{SETA}"/></marker></defs>',
     f'<rect x="1" y="1" width="{LARG - 2}" height="{y(ANO1) + 8}" fill="#fff" stroke="#000" stroke-width="2"/>']

# linhas das décadas, com o ano à direita, acima da linha
for ano in range(1960, 2020, 10):
    s.append(f'<line x1="10" y1="{y(ano)}" x2="{LARG - 10}" y2="{y(ano)}" stroke="#888" stroke-width="2"/>')
    s.append(f'<text x="{LARG - 12}" y="{y(ano) - 7}" text-anchor="end" font-size="{FS}" fill="#000">{ano}</text>')

# arestas
for a, b in A:
    (ya, xa), (yb, xb) = (y(L[a][0]), L[a][1]), (y(L[b][0]), L[b][1])
    dx, dy = xb - xa, yb - ya
    x1, y1 = borda(a, dx, dy)
    x2, y2 = borda(b, -dx, -dy)
    s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" '
             f'stroke-width="1.2" marker-end="url(#m)"/>')


def caixa(x, yc, tipo, texto):
    fundo, cb, ct = COR[tipo]
    w = larg(texto)
    peso = ' font-weight="bold"' if tipo == "c" else ""
    rx = 8 if tipo == "oo" else 2
    s.append(f'<rect x="{x - w / 2:.1f}" y="{yc - ALT_BOX / 2}" width="{w:.1f}" height="{ALT_BOX}" '
             f'rx="{rx}" fill="{fundo}" stroke="{cb}"/>')
    s.append(f'<text x="{x}" y="{yc + FS * 0.36:.1f}" text-anchor="middle" font-size="{FS}" '
             f'fill="{ct}"{peso}>{html.escape(texto)}</text>')


for nome, (ano, x, tipo) in L.items():
    caixa(x, y(ano), tipo, nome)

# legenda, no canto inferior esquerdo
caixa(205, y(2003), "", "não orientada a objetos")
caixa(205, y(2003) + 44, "oo", "orientada a objetos")
caixa(205, y(2003) + 88, "c", "linha que levou ao C")
s.append(f'<text x="{LARG - 12}" y="{y(ANO1) - 8}" text-anchor="end" font-size="{FS - 4}" '
         f'font-style="italic">adaptado de: Wikipédia</text>')
s.append("</svg>")

svg = AQUI / "genealogia.svg"
svg.write_text("\n".join(s))
subprocess.run(["rsvg-convert", "-z", "1.6", "-o", str(AQUI / "genealogia.png"), str(svg)], check=True)
print("ok")
