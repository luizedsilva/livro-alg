-- =========================================================
-- exemplos.lua
-- Nome de cada programa executável do livro na pasta exemplo/ do jswi,
-- usado no link e no QR code dos formatos impressos (simples.lua) e na
-- exportação dos programas para o jswi (scripts/exportar-exemplos.lua).
--
-- O nome é o atributo "exemplo" do bloco, se houver:
--
--   ```{.simples .executavel exemplo="olamundo"}
--
-- Sem ele, é "<capítulo>-<programa>": o prefixo do nome do arquivo (o
-- "9" de 9-repeticao.qmd, o "a" de a-linguagem-simples.qmd) e o nome
-- depois de "programa". Um nome repetido no mesmo capítulo ganha -2, -3…
-- (9-media, 9-media-2).
--
-- O jswi abre o exemplo em <jswi-url>?exemplo=<nome>.
-- =========================================================

local M = {}

-- "chapters/9-repeticao.qmd" -> "9"; "index.qmd" -> "index"
local function prefixo(arquivo)
  local base = (arquivo or ""):match("([^/\\]+)$") or ""
  base = base:gsub("%.%w+$", "")
  return base:match("^([%w]+)%-") or base
end

local function nome_programa(codigo)
  return codigo:match("^%s*programa%s+([%w_]+)") or "exemplo"
end

-- Cria um contador de nomes para um arquivo .qmd. Chame-o com cada bloco
-- executável, na ordem do texto.
function M.novo(arquivo)
  local usados = {}
  local pre = prefixo(arquivo)
  return function(el)
    local nome = el.attributes["exemplo"]
    if not nome or nome == "" then
      nome = pre .. "-" .. nome_programa(el.text):lower():gsub("_", "-")
    end
    local final, n = nome, 1
    while usados[final] do
      n = n + 1
      final = nome .. "-" .. n
    end
    usados[final] = true
    return final
  end
end

function M.url(jswi_url, nome)
  return jswi_url .. "?exemplo=" .. nome
end

function M.executavel(el)
  return el.classes:includes("simples") and el.classes:includes("executavel")
end

return M
