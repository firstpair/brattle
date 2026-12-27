// Render at 216 ppi. Each column follows one invalid export in replay.csv.
#set page(width: 724pt, height: 724pt / 3, margin: 0pt, fill: rgb("#03263d"))
#set text(font: "Avenir Next", fill: white)
#let data = csv("../evidence/replay.csv", row-type: dictionary)
#let failures(history) = data.filter(r => r.file.ends-with("-bad-" + history + ".ndjson")).map(r => r.at("300d6f8") == "0")
#let warm = failures("all")
#let cold = failures("none")
#assert(warm.len() == 45 and cold.len() == 45)
#let ochre = rgb("#ffcf79")
#let sea = rgb("#68c9bd")
#let muted = rgb("#356176")
#let at(x,y,body) = place(top+left,dx:x,dy:y,body)
#at(49pt,24pt,text(size: 12pt,weight:"bold",tracking:1.1pt,fill:sea)[PLUPLU  /  EXPERIMENTAL BUILD 300d6f8])
#at(49pt,50pt,text(size: 21pt,weight:"bold")[False acceptances on 45 ill-typed terms])
#let row(y,caption,points) = {
  at(49pt,y,text(size:14pt,weight:"medium")[#caption])
  let count = points.filter(x => x).len()
  at(578pt,y - 3pt,block(width:97pt,align(right,text(size:18pt,weight:"bold",fill:ochre)[#count / 45])))
  for (i,bad) in points.enumerate() {
    at(49pt + 14pt * i, y + 23pt,circle(radius:4.8pt,fill:if bad {ochre} else {none},stroke:if bad {none} else {1pt+sea}))
  }
}
#for i in range(45) {
  at(53.8pt+14pt*i,123pt,line(angle:90deg,length:14pt,stroke:0.7pt+muted))
}
#row(91pt,"With five earlier definitions",warm)
#row(155pt,"Without them",cold)
#at(49pt,215pt,line(length:626pt,stroke:.6pt+muted))
