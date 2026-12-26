-- The two cards sit alongside one another when they fit at book size.
function Div(d)
  if not d.classes:includes("twin") then return nil end
  local a,b = d.content[1].content[2].text, d.content[2].content[2].text
  local widest = 0
  for line in (a.."\n"..b):gmatch("[^\n]+") do
    widest = math.max(widest,utf8.len(line))
  end
  local function card(name,s)
    return '#listing("'..name..'", [\n```\n'..s..'\n```\n])'
  end
  local x,y = card("Blood",a),card("Rattle",b)
  local panel = x.."\n\n"..y
  if widest<=50 then
    panel = '#grid(columns:(1fr,1fr),gutter:10pt,['..x..'],['..y..'])'
  end
  return pandoc.RawBlock("typst","\n"..panel.."\n")
end

function Header(h)
  if h.level==2 and (h.identifier=="an-expression-with-no-machine-instruction" or h.identifier=="exercise-3.-make-bad-tickets-visible" or h.identifier=="check-both-archives" or h.identifier=="identities-worth-keeping") then
    return {pandoc.RawBlock("typst","#pagebreak(weak:true)"), h}
  end
end

-- The reflowable editions open chapter one with the banner. Put it on
-- the title page in print so it stays with the title and author.
function Pandoc(doc)
  local banner = doc.blocks[2]
  if banner.t == "Figure" then banner = banner.content[1] end
  assert(banner.content[1].t == "Image" and banner.content[1].src == "cover/headboard.png")
  doc.meta.artwork = pandoc.MetaInlines({banner.content[1]})
  doc.blocks:remove(2)
  return doc
end
