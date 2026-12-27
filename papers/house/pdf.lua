-- Puts the headboard, once a paper has one, above the title in print.
local function meta(meta)
  if meta.headboard_image then
    local path = pandoc.utils.stringify(meta.headboard_image)
    meta.artwork = pandoc.MetaInlines({ pandoc.Image({}, path, "", { width = "100%" }) })
  end
  return meta
end

-- Lets a picture move to the top or bottom of a page, and the text fill the space.
local function figure(figure)
  return { pandoc.RawBlock("typst", "#[\n#set figure(placement: auto)"), figure, pandoc.RawBlock("typst", "]") }, false
end

-- ::: {.beside} sets a narrow picture, which comes first in it, to the right of its text.
local function div(div)
  if div.classes:includes("casebooks") then
    local out = pandoc.Blocks({ pandoc.RawBlock("typst", "#casebooks(") })
    for _, book in ipairs(div.content) do
      out:insert(pandoc.RawBlock("typst", "["))
      out:insert(book)
      out:insert(pandoc.RawBlock("typst", "],"))
    end
    out:insert(pandoc.RawBlock("typst", ")"))
    return out, false
  end
  if not div.classes:includes("beside") then return nil end
  local out = pandoc.Blocks({ pandoc.RawBlock("typst", "#beside[") })
  out:insert(div.content[1])
  out:insert(pandoc.RawBlock("typst", "]["))
  for i = 2, #div.content do out:insert(div.content[i]) end
  out:insert(pandoc.RawBlock("typst", "]"))
  return out, false
end

return { { traverse = "topdown", Meta = meta, Figure = figure, Div = div } }
