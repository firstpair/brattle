-- Puts the headboard, once a paper has one, above the title in print.
function Meta(meta)
  if meta.headboard_image then
    local path = pandoc.utils.stringify(meta.headboard_image)
    meta.artwork = pandoc.MetaInlines({ pandoc.Image({}, path, "", { width = "100%" }) })
  end
  return meta
end

-- Lets a picture move to the top or bottom of a page, and the text fill the space.
function Figure(figure)
  return { pandoc.RawBlock("typst", "#[\n#set figure(placement: auto)"), figure, pandoc.RawBlock("typst", "]") }
end
