# Algoritmos: uma abordagem interativa com a linguagem Simples

Livro de introdução a algoritmos e programação, escrito com o [Quarto](https://quarto.org/docs/books)
a partir dos slides da disciplina de Algoritmos da UNIFAL-MG.

Os algoritmos são escritos na linguagem **Simples** e, na versão online, podem ser executados e
depurados na própria página, com o [jswi](https://luizedsilva.github.io/jswi/) (compilador Simples e
máquina virtual MVS no navegador). No PDF e no EPUB, os mesmos programas aparecem como código, com
realce de sintaxe.

- Versão online: <https://luizedsilva.github.io/livro-alg/>
- jswi: <https://github.com/luizedsilva/jswi>

## Organização

| Arquivo ou pasta | Conteúdo |
| --- | --- |
| `_quarto.yml` | Configuração do livro: capítulos, formatos (HTML, PDF, EPUB) e endereço do jswi. |
| `index.qmd` | Prefácio (página inicial do site). |
| `chapters/` | Capítulos, apêndices, referências (`referencias.bib`) e imagens (`images/`). |
| `simples.lua` | Filtro que transforma os blocos `{.simples .executavel}` em programas executáveis (HTML). |
| `simples.xml` | Realce de sintaxe da linguagem Simples (PDF, EPUB e HTML). |
| `styles.css`, `include-in-header.tex` | Estilos do HTML/EPUB e do PDF. |
| `.github/workflows/publish.yml` | Publica o HTML no GitHub Pages a cada push na branch `main`. |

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
```

O PDF precisa de uma distribuição LaTeX (por exemplo, `quarto install tinytex`).

## Licença

[CC BY-NC-SA 4.0](LICENSE).
