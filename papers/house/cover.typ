// The cover of a paper: its headboard, if there is one yet, over its title.
//   typst compile --root .. --ppi 200 --input paper=NAME cover.typ ../NAME/art/cover.png
#let meta = yaml("../" + sys.inputs.paper + "/metadata.yaml")
#let art = sys.inputs.at("art", default: "")
#let ink = rgb("#03263d")
#set page(width: 8in, height: 12in, margin: 0pt, fill: ink)
#set text(font: "Avenir Next", fill: white)
#if art != "" { image("../" + sys.inputs.paper + "/" + art, width: 100%) }
#pad(x: 52pt, top: if art == "" { 200pt } else { 48pt })[
  #text(size: 13pt, weight: "bold", tracking: 1.6pt, fill: rgb("#ffcf79"))[FIRST PAIR / WHITE PAPER]
  #v(18pt)
  #block[#set par(leading: .3em); #text(size: 58pt, weight: "bold", tracking: -1.5pt, meta.title)]
  #v(10pt)
  #block(width: 85%)[#set par(leading: .45em); #text(size: 22pt, meta.subtitle)]
]
#place(bottom + left, dx: 52pt, dy: -46pt, text(size: 16pt)[#meta.author])
