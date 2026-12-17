# Algoritmos: uma abordagem interativa com a linguagem Simples

Livro de introdução a algoritmos e programação, escrito com o [Quarto](https://quarto.org/docs/books)
a partir dos slides da disciplina de Algoritmos da UNIFAL-MG.

Os algoritmos são escritos na linguagem **Simples** e, na versão online, podem ser executados e
depurados na própria página, com o [jswi](https://luizedsilva.github.io/jswi/) (compilador Simples e
máquina virtual MVS no navegador). No PDF e no EPUB, os mesmos programas aparecem como código, com
realce de sintaxe.

- Versão online: <https://luizedsilva.github.io/livro-alg/>
- Slides das aulas: <https://luizedsilva.github.io/livro-alg/slides/>
- jswi: <https://github.com/luizedsilva/jswi>

## Organização

| Arquivo ou pasta | Conteúdo |
| --- | --- |
| `_quarto.yml` | Configuração do livro: capítulos, formatos (HTML, PDF, EPUB) e endereço do jswi. |
| `index.qmd` | Prefácio (página inicial do site). |
| `chapters/dedicatoria.qmd` | Dedicatória. No PDF ela vem de `before-body.tex` (ao alterar um texto, altere o outro); `dedicatoria.lua` a põe antes do Prefácio no EPUB e no DOCX. |
| `chapters/` | Capítulos, apêndices, referências (`referencias.bib`) e imagens (`images/`). |
| `simples.lua` | Filtro que transforma os blocos `{.simples .executavel}` em programas executáveis (HTML) e põe o QR code e o link do jswi abaixo deles (PDF, EPUB, DOCX). |
| `exemplos.lua`, `scripts/exportar-exemplos.lua` | Nome de cada programa na pasta `exemplo/` do jswi e a cópia dos programas para lá; veja [QR codes e links para o jswi](#qr-codes-e-links-para-o-jswi). |
| `simples.xml` | Realce de sintaxe da linguagem Simples (PDF, EPUB e HTML). |
| `styles.css`, `include-in-header.tex` | Estilos do HTML/EPUB e do PDF. |
| `slides/` | Slides das aulas (reveal.js), um projeto Quarto à parte; veja [Slides das aulas](#slides-das-aulas). |
| `.github/workflows/publish.yml` | Publica o HTML e os slides no GitHub Pages a cada push na branch `main`. |

Cada capítulo traz, num comentário, a aula dos slides em que se baseia
(`Algoritmos/Material/Aulas`). As partes ainda não escritas estão marcadas com `<!-- A escrever. -->`.

## Programas executáveis

````markdown
```{.simples .executavel entrada="12 30"}
programa soma
    inteiro x y
inicio
    leia x
    leia y
    escreva "Soma: " (x + y)
fimprograma
```
````

- `.executavel`: no HTML, o bloco vira um editor do jswi (Executar, Depurar, Depuração MVS, Código
  MVS). Sem essa classe, o bloco `{.simples}` é só código com realce.
- `entrada` (opcional): valores sugeridos para os `leia`, separados por espaço. No HTML, o leitor
  digita cada valor no terminal da página, e a sugestão aparece abaixo do editor como
  *Experimente digitar:*. No PDF e no EPUB, aparece abaixo do código como *Entrada:*.
- `altura` (opcional): altura do editor, por exemplo `altura="14em"`.
- `exemplo` (opcional): nome do programa na pasta `exemplo/` do jswi, usado no link e no QR code
  dos formatos impressos (veja abaixo).

### QR codes e links para o jswi

No PDF, no EPUB e no DOCX, cada programa executável traz um QR code e um link que o abrem no jswi,
por exemplo <https://luizedsilva.github.io/jswi/?exemplo=7-soma>. O jswi lê o programa da sua pasta
[`exemplo/`](https://github.com/luizedsilva/jswi/tree/main/exemplo), um arquivo `.simples` por
programa.

O nome é `<capítulo>-<programa>`: o prefixo do arquivo do capítulo (o `9` de `9-repeticao.qmd`, o
`a` de `a-linguagem-simples.qmd`) e o nome depois de `programa`, com `_` trocado por `-`. Um nome
repetido no mesmo capítulo ganha `-2`, `-3`… (`9-maior`, `9-maior-2`). O atributo `exemplo` dá
outro nome: o programa do Prefácio é `exemplo="olamundo"`. A regra está em `exemplos.lua`, usada
pelo filtro e pelo script de exportação.

**Depois de acrescentar, tirar, reordenar ou alterar um programa executável**, copie os programas
para o jswi e publique o jswi:

```bash
pandoc lua scripts/exportar-exemplos.lua ../caminho/do/jswi/exemplo
cd ../caminho/do/jswi && npm test     # compila e executa todos os exemplos
git add exemplo && git commit -m "Exemplos do livro de Algoritmos" && git push
```

Inserir um programa no meio de um capítulo não muda o nome dos outros, a não ser que ele tenha o
mesmo nome de programa de outro do mesmo capítulo: aí os sufixos `-2`, `-3`… mudam. Para fixar um
nome, use o atributo `exemplo`.

No PDF, o QR code é desenhado pelo pacote `qrcode` do LaTeX (`\exemplojswi`, em
`include-in-header.tex`). No EPUB e no DOCX, é uma imagem gerada pelo programa `qrencode`
(`sudo apt install qrencode`); sem ele, fica só o link.

Os algoritmos em pseudocódigo vão em blocos ```` ```pseudocodigo ````: as palavras das estruturas de
controle (`algoritmo`, `se`, `então`, `senão`, `fim-se`, `repita`, `interrompa`, `fim-repita`,
`refinamento`…) aparecem em negrito e em destaque, e o resto fica como texto comum. As palavras estão
em `pseudocodigo.xml`.

O jswi é carregado de `jswi-url` (em `_quarto.yml`), por padrão o site do jswi, que acompanha a
versão mais recente. Para fixar uma versão, use um commit pelo jsDelivr:
`https://cdn.jsdelivr.net/gh/luizedsilva/jswi@<commit>/`.

A especificação da linguagem está no apêndice `chapters/a-linguagem-simples.qmd`, copiada do README
do jswi: ao mudar a linguagem, atualize os dois.

## Gerar o livro

```bash
quarto preview            # site com atualização automática
quarto render             # HTML, PDF e EPUB em _book/
quarto render --to pdf    # só um formato
quarto render --to docx   # DOCX (não está na lista de formatos do _quarto.yml)
```

O PDF precisa de uma distribuição LaTeX (por exemplo, `quarto install tinytex`).

## Slides das aulas

A pasta `slides/` tem os slides das 15 aulas, um arquivo por aula (`aula01-algoritmos.qmd` …
`aula15-arquivos.qmd`), feitos a partir dos capítulos do livro. É um projeto Quarto separado,
no formato [reveal.js](https://quarto.org/docs/presentations/revealjs/) (HTML), com os mesmos
programas executáveis do livro.

| Arquivo | Conteúdo |
| --- | --- |
| `slides/_quarto.yml` | Configuração: tamanho do slide (1280×720), tema, rodapé, filtro `../simples.lua` e endereço do jswi. |
| `slides/index.qmd` | Página inicial, com a lista das aulas e os links para os capítulos. |
| `slides/slides.scss` | Tema: cores da capa, títulos e tamanho dos editores. |
| `slides/jswi-reveal.html` | Redesenha os editores ao trocar de slide e corrige a posição do cursor quando o slide é ampliado ou reduzido. |
| `slides/images` | Link para `chapters/images`: os slides usam as figuras do livro. |

Para gerar, rode os comandos **na pasta do livro** (`livro-alg`), não dentro de `slides/`:

```bash
quarto render slides                # todas as aulas em slides/_site/
quarto render slides/aula08-condicao.qmd   # só uma aula
quarto preview slides               # com atualização automática
```

Para abrir sem o preview, use `xdg-open slides/_site/index.html`. Na apresentação, `F` põe em tela
cheia, `S` abre as notas do apresentador e `M` abre o menu com a lista dos slides.

Nos slides, o editor fica ao lado do terminal (`jswi-layout: page` em `slides/_quarto.yml`). Um
programa longo pode usar a classe `.alto`, que deixa o editor mais alto:
```` ```{.simples .executavel .alto entrada="..."} ````. Para uma aula nova, copie uma das existentes:
cada uma começa com os objetivos e termina com *Exercícios* e *Experimente aqui*. Os slides de
seção usam `# Título {background-color="#1e3a34"}`.

No GitHub, o workflow gera os slides depois do livro e os copia para `_book/slides`; por isso eles
ficam em `…/livro-alg/slides/`.

## Licença

[CC BY-NC-SA 4.0](LICENSE).
