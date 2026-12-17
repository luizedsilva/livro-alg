-- =========================================================
-- Copia os programas executáveis do livro para a pasta exemplo/ do jswi,
-- de onde o link e o QR code dos formatos impressos os abrem
-- (<jswi-url>?exemplo=<nome>).
--
-- Uso, na pasta do livro:
--
--   pandoc lua scripts/exportar-exemplos.lua ../caminho/do/jswi/exemplo
--
-- Para cada bloco {.simples .executavel} de index.qmd e chapters/*.qmd,
-- grava <nome>.simples, com o nome dado por exemplos.lua (o mesmo do link
-- impresso), e grava exemplos.json com a lista dos programas e a entrada
-- sugerida de cada um. Os .simples da pasta que não vêm mais do livro são
-- apagados.
-- =========================================================

local destino = arg[1]
if not destino then
  io.stderr:write("uso: pandoc lua scripts/exportar-exemplos.lua <pasta exemplo do jswi>\n")
  os.exit(1)
end

local raiz = pandoc.path.directory(pandoc.path.directory(arg[0]))
if raiz == "" then raiz = "." end
local exemplos = dofile(pandoc.path.join({ raiz, "exemplos.lua" }))

local function ler(arquivo)
  local f = assert(io.open(arquivo, "r"))
  local s = f:read("a")
  f:close()
  return s
end

local function gravar(arquivo, texto)
  local f = assert(io.open(arquivo, "w"))
  f:write(texto)
  f:close()
end

-- arquivos na ordem do livro: o prefácio, depois os capítulos e apêndices
local arquivos = { "index.qmd" }
local capitulos = {}
for _, f in ipairs(pandoc.system.list_directory(pandoc.path.join({ raiz, "chapters" }))) do
  if f:match("%.qmd$") then table.insert(capitulos, f) end
end
local function ordem(f)
  local n = f:match("^(%d+)%-")
  return n and string.format("0%03d", tonumber(n)) or ("1" .. f)
end
table.sort(capitulos, function(a, b) return ordem(a) < ordem(b) end)
for _, f in ipairs(capitulos) do table.insert(arquivos, "chapters/" .. f) end

local lista, gravados = {}, {}
for _, arquivo in ipairs(arquivos) do
  local doc = pandoc.read(ler(pandoc.path.join({ raiz, arquivo })), "markdown")
  local proximo = exemplos.novo(arquivo)
  doc:walk({
    CodeBlock = function(el)
      if not exemplos.executavel(el) then return nil end
      local nome = proximo(el)
      if gravados[nome] then
        io.stderr:write("nome repetido: " .. nome .. " (" .. arquivo .. ")\n")
        os.exit(1)
      end
      gravados[nome] = true
      gravar(pandoc.path.join({ destino, nome .. ".simples" }), el.text .. "\n")
      local item = { nome = nome, arquivo = arquivo }
      local entrada = el.attributes["entrada"]
      if entrada and entrada ~= "" then item.entrada = entrada end
      table.insert(lista, item)
    end,
  })
end

-- exemplos.json: um programa por linha, na ordem do livro
local linhas = {}
for _, item in ipairs(lista) do
  table.insert(linhas, "  " .. pandoc.json.encode(item))
end
gravar(pandoc.path.join({ destino, "exemplos.json" }), "[\n" .. table.concat(linhas, ",\n") .. "\n]\n")

local apagados = 0
for _, f in ipairs(pandoc.system.list_directory(destino)) do
  local nome = f:match("^(.+)%.simples$")
  if nome and not gravados[nome] then
    os.remove(pandoc.path.join({ destino, f }))
    apagados = apagados + 1
  end
end

print(#lista .. " programas gravados em " .. destino
  .. (apagados > 0 and (" (" .. apagados .. " antigos apagados)") or ""))
