-- The shared HTML builder numbers headings. Papers don't.
function Header(h)
  h.classes:insert("unnumbered")
  return h
end
