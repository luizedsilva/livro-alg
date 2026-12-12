#!/usr/bin/env python3
"""Gera a capa: capa.html (fontes embutidas), PDF de impressão e PNGs.

Uso:  python3 gerar.py                 # capa para gráfica (160 x 230 mm)
      python3 gerar.py kdp [páginas]   # capa para o Amazon KDP (6,69" x 9,61")
      python3 gerar.py kdp largura=14.213
                                       # capa com a largura total (pol) que o
                                       # KDP informa no pré-visualizador

Mesma estrutura da capa do livro Programação Lógica com Prolog
(capa-livro-prolog/gerar.py): verso, lombada e frente lado a lado; a frente
tem um painel escuro com uma ilustração, aqui um fluxograma de repetição.

Na versão KDP o número de páginas é lido de ../_kdp/impresso/*.pdf
se não for informado. A lombada é calculada para papel branco com miolo
preto e branco; se o KDP pedir outra largura, informe largura=...
"""
import base64, pathlib, subprocess, html, sys, tempfile, re

AQUI = pathlib.Path(__file__).resolve().parent
OUT = AQUI / "exportacao"
OUT.mkdir(exist_ok=True)

LOMBADA = 8         # mm, para a gráfica (156 p. em offset 75 g): confirme com ela

# ---------------- Fontes embutidas ----------------
FONTES = [
    ("EB Garamond", "normal", "/usr/share/fonts/woff/ebgaramond/EBGaramond12-Regular.woff", "woff"),
    ("EB Garamond", "italic", "/usr/share/fonts/woff/ebgaramond/EBGaramond12-Italic.woff", "woff"),
    ("EB Garamond SC", "normal", "/usr/share/fonts/woff/ebgaramond/EBGaramondSC12-Regular.woff", "woff"),
    ("DejaVu Sans Mono", "normal", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", "truetype"),
]
css = []
for fam, estilo, arq, fmt in FONTES:
    b64 = base64.b64encode(pathlib.Path(arq).read_bytes()).decode()
    mime = "font/woff" if fmt == "woff" else "font/ttf"
    css.append(f'@font-face{{font-family:"{fam}";font-style:{estilo};font-weight:400;'
               f'src:url(data:{mime};base64,{b64}) format("{fmt}");}}')

# ---------------- Fluxograma ----------------
FS = 3.3            # tamanho da fonte mono (mm)
CW = FS * 0.602     # largura de um caractere DejaVu Sans Mono
H = 7.0             # altura das caixas
VERDE, VERDE2 = "#1e3a34", "#284a42"
CREME, OURO, CINZA, BORDA = "#f3eee3", "#b8924a", "#93aaa2", "#4f7268"
CX = 66             # coluna principal

svg = [f'<defs><marker id="seta" viewBox="0 0 6 6" refX="5.4" refY="3" markerWidth="5" '
       f'markerHeight="5" orient="auto"><path d="M0,0 L6,3 L0,6 z" fill="{CINZA}"/></marker></defs>']


def texto(x, y, t, cor=CREME, tam=FS):
    t = html.escape(t)
    return (f'<text x="{x}" y="{y + tam * 0.36:.2f}" text-anchor="middle" font-family="DejaVu Sans Mono" '
            f'font-size="{tam}" fill="{cor}" xml:space="preserve">{t}</text>')


def rotulo(x, y, t, anc="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anc}" font-family="EB Garamond" font-style="italic" '
            f'font-size="4" fill="{OURO}">{t}</text>')


def seta(pontos):
    d = " ".join(f"{'M' if i == 0 else 'L'}{x:.2f},{y:.2f}" for i, (x, y) in enumerate(pontos))
    return (f'<path d="{d}" fill="none" stroke="{CINZA}" stroke-width=".35" '
            f'marker-end="url(#seta)"/>')


def largura(t):
    return len(t) * CW + 7


def oval(x, y, t):
    w = largura(t)
    svg.append(f'<rect x="{x - w / 2:.2f}" y="{y - H / 2}" width="{w:.2f}" height="{H}" rx="{H / 2}" '
               f'fill="{VERDE2}" stroke="{OURO}" stroke-width=".35"/>')
    svg.append(texto(x, y, t, OURO))
    return w


def caixa(x, y, t):
    w = largura(t)
    svg.append(f'<rect x="{x - w / 2:.2f}" y="{y - H / 2}" width="{w:.2f}" height="{H}" rx=".8" '
               f'fill="{VERDE2}" stroke="{BORDA}" stroke-width=".35"/>')
    svg.append(texto(x, y, t))
    return w


def paralelogramo(x, y, t):
    w, k = largura(t) + 2, 2.4
    x0, x1, y0, y1 = x - w / 2, x + w / 2, y - H / 2, y + H / 2
    svg.append(f'<path d="M{x0 + k:.2f},{y0} L{x1 + k:.2f},{y0} L{x1 - k:.2f},{y1} L{x0 - k:.2f},{y1} z" '
               f'fill="{VERDE2}" stroke="{BORDA}" stroke-width=".35"/>')
    svg.append(texto(x, y, t))
    return w


def losango(x, y, t, w=38, h=17):
    svg.append(f'<path d="M{x},{y - h / 2} L{x + w / 2},{y} L{x},{y + h / 2} L{x - w / 2},{y} z" '
               f'fill="{VERDE2}" stroke="{OURO}" stroke-width=".35"/>')
    svg.append(texto(x, y, t, OURO))
    return w, h


Y = {"ini": 34, "leia": 49, "i1": 63, "dec": 82, "esc": 102, "inc": 117}
oval(CX, Y["ini"], "início")
paralelogramo(CX, Y["leia"], "leia N")
caixa(CX, Y["i1"], "I ← 1")
dw, dh = losango(CX, Y["dec"], "I ≤ N ?")
paralelogramo(CX, Y["esc"], "escreva I")
winc = caixa(CX, Y["inc"], "I ← I + 1")
FX = 126
wfim = oval(FX, Y["dec"], "fim")

# setas da coluna principal
for a, b, extra in [("ini", "leia", 0), ("leia", "i1", 0), ("i1", "dec", dh / 2 - H / 2),
                    ("dec", "esc", 0), ("esc", "inc", 0)]:
    y0 = Y[a] + (dh / 2 if a == "dec" else H / 2)
    y1 = Y[b] - (dh / 2 if b == "dec" else H / 2)
    svg.append(seta([(CX, y0), (CX, y1)]))
# volta da repetição: sai da esquerda de I ← I + 1 e entra no losango pela esquerda
XV = CX - dw / 2 - 12
svg.append(seta([(CX - winc / 2, Y["inc"]), (XV, Y["inc"]), (XV, Y["dec"]), (CX - dw / 2, Y["dec"])]))
# saída da repetição
svg.append(seta([(CX + dw / 2, Y["dec"]), (FX - wfim / 2, Y["dec"])]))
svg.append(rotulo(CX + 2.5, Y["dec"] + dh / 2 + 4.5, "sim"))
svg.append(rotulo((CX + dw / 2 + FX - wfim / 2) / 2, Y["dec"] - 2.5, "não", "middle"))

modelo = (AQUI / "capa-modelo.html").read_text()
pagina = (modelo.replace("/*FONTES*/", "\n".join(css))
                .replace("<!--FLUXOGRAMA-->", "\n        ".join(svg)))

# ---------------- Capa para o Amazon KDP ----------------
if len(sys.argv) > 1 and sys.argv[1] == "kdp":
    largura_kdp = None
    args = sys.argv[2:]
    for a in list(args):
        if a.startswith("largura="):
            largura_kdp = float(a.split("=", 1)[1])
            args.remove(a)
    if args:
        paginas = int(args[0])
    else:
        miolo = sorted((AQUI.parent / "_kdp" / "impresso").glob("*.pdf"))
        if not miolo:
            sys.exit("Informe o número de páginas: python3 gerar.py kdp <páginas>")
        info = subprocess.run(["pdfinfo", str(miolo[0])], capture_output=True, text=True).stdout
        paginas = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    POL = 25.4
    larg_mm, alt_mm = 6.69 * POL, 9.61 * POL     # tamanho do livro no KDP
    sangria_mm = 0.125 * POL
    lombada_mm = paginas * 0.002252 * POL        # papel branco, miolo preto e branco
    if largura_kdp:                              # largura total dada pelo KDP
        lombada_mm = (largura_kdp - 2 * 6.69 - 2 * 0.125) * POL
    # O desenho foi feito para 160 mm de largura: amplia tudo na mesma escala.
    k = larg_mm / 160
    total_w = 2 * larg_mm + lombada_mm + 2 * sangria_mm
    total_h = alt_mm + 2 * sangria_mm
    extra = f"""
:root {{ --altura: {alt_mm / k:.3f}mm; --lombada: {lombada_mm / k:.3f}mm; --sangria: {sangria_mm / k:.3f}mm; }}
@page {{ size: {total_w:.3f}mm {total_h:.3f}mm; margin: 0; }}
.capa {{ transform: scale({k:.6f}); transform-origin: 0 0; }}
/* o KDP imprime o código de barras do ISBN no canto inferior direito do verso */
.verso .isbn {{ display: none; }}
"""
    pagina_kdp = re.sub(r"@page \{ size: [^;]*;", "@page {", pagina).replace("</style>", extra + "</style>")
    with tempfile.TemporaryDirectory() as tmp:
        arq = pathlib.Path(tmp) / "capa-kdp.html"
        arq.write_text(pagina_kdp)
        pdf = OUT / "kdp-capa-completa.pdf"
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", arq.as_uri()], check=True, capture_output=True)
    # O Chrome arredonda o tamanho da página a 1/96"; o KDP confere a medida
    # exata, então a página é reescalada para o tamanho calculado.
    from pypdf import PdfReader, PdfWriter
    leitor = PdfReader(pdf)
    escritor = PdfWriter()
    for pg in leitor.pages:
        pg.scale_to(total_w / POL * 72, total_h / POL * 72)
        escritor.add_page(pg)
    with open(pdf, "wb") as f:
        escritor.write(f)
    print(f"{paginas} páginas, lombada {lombada_mm:.2f} mm; "
          f"capa {total_w / POL:.3f} x {total_h / POL:.3f} pol -> {pdf.name}")
    sys.exit()

(AQUI / "capa.html").write_text(pagina)

# ---------------- PDF de impressão (capa completa, com sangria) ----------------
pdf = OUT / "capa-completa-impressao.pdf"
subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}", (AQUI / "capa.html").as_uri()],
               check=True, capture_output=True)

# ---------------- PNGs ----------------
DPI = 300
mm = lambda v: round(v / 25.4 * DPI)
# capa completa 300 dpi
subprocess.run(["pdftoppm", "-png", "-r", str(DPI), "-singlefile", str(pdf),
                str(OUT / "capa-completa-300dpi")], check=True)
# frente sem sangria (para e-book e divulgação): começa depois do verso e da lombada
x0 = 3 + 160 + LOMBADA
subprocess.run(["pdftoppm", "-png", "-r", str(DPI), "-singlefile",
                "-x", str(mm(x0)), "-y", str(mm(3)), "-W", str(mm(160)), "-H", str(mm(230)),
                str(pdf), str(OUT / "frente-300dpi")], check=True)
subprocess.run(["magick", str(OUT / "frente-300dpi.png"), "-resize", "1600x2300!",
                "-quality", "92", str(OUT / "ebook-capa-1600x2300.jpg")], check=True)
print("ok")
