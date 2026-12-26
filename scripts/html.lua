-- The shared HTML builder numbers headings. Keep the manuscript's chapter numbers instead.
function Header(h)
  h.classes:insert("unnumbered")
  return h
end
