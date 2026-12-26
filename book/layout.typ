#let ink = rgb("#102c39")
#let sea = rgb("#066964")
#let clay = rgb("#ad3826")
#let mist = rgb("#eff6f4")
#let sand = rgb("#fcf2ea")
#let sans = "Avenir Next"
#let mono = ("Menlo","STIX Two Math","Arial Unicode MS")
#let label(s) = text(font:sans,weight:"bold",size:9pt,tracking:1pt,s)
#let rule() = line(length:100%, stroke:.6pt+rgb("#aec7c1"))
#set document(title:"Blood and Rattle, Side by Side",author:"Alexy Khrabrov")
#set page(width:8.5in,height:12.75in,margin:(x:49pt,top:65pt,bottom:61pt),
  header: context if counter(page).get().first()>1 [
    #text(fill:clay)[#label("BLOOD")] #label(" / ") #text(fill:sea)[#label("RATTLE")]
    #h(1fr) #label("SIDE BY SIDE")
    #v(-5pt)
    #rule()
  ],
  footer: context if counter(page).get().first()>1 [
    #rule()
    #v(-5pt)
    #text(font:sans,size:9pt)[First Pair Press #h(1fr) #counter(page).display("1")]
  ])
#set text(font:("STIX Two Text","STIX Two Math","Menlo"),size:11.65pt,fill:ink,lang:"en")
#set par(leading:.51em,spacing:.84em)
#set list(indent:3pt,spacing:4pt)
#set enum(indent:3pt,spacing:4pt)
#show link: set text(fill:sea)
#show heading: set text(font:sans,weight:"bold")
#show heading.where(level:1): set text(size:25pt,tracking:-.5pt)
#show heading.where(level:2): set text(size:15pt,fill:sea)
#show heading.where(level:3): set text(size:12pt,fill:clay)
#show heading.where(level:1): it => { pagebreak(weak:true); it }
#show raw: set text(font:mono,size:.84em,fill:ink)
#show raw.where(block:true): it => block(width:100%,inset:(x:11pt,y:9pt),fill:mist,stroke:(left:2pt+sea),breakable:false)[
  #set par(leading:.4em)
  #set text(size:10.5pt)
  #it
]
#let listing(language,code) = {
  let a = language=="Blood"
  block(width:100%,inset:(x:9pt,y:10pt),fill:if a {sand} else {mist},breakable:false)[
    #show raw.where(block:true): it => text(font:mono,size:if it.text.split("\n").any(l=>l.len()>50) {9.2pt} else {7.9pt},it.text)
    #set par(leading:.32em,spacing:.4em)
    #text(fill:if a {clay} else {sea})[#label(upper(language))]
    #v(3pt)
    #code
  ]
}
#set table(inset:6pt,stroke:none,fill:(x,y)=>if y==0 {ink} else if calc.odd(y) {mist} else {white})
#show table: set text(font:sans,size:10pt)
#show table.cell: set align(left)
#show table.cell.where(y:0): set text(fill:white,weight:"bold")
#show table: it => {show raw:set text(size:8.3pt);it}
#show figure:set block(breakable:true)
#v(49pt)
#text(fill:sea)[#label("FIRST PAIR  /  PROGRAMMING")]
#v(18pt)
#block(width:100%,fill:ink,inset:25pt)[
  #set text(font:sans,fill:white)
  #text(size:38pt,weight:"bold",tracking:-1pt)[Blood and Rattle, \
  Side by Side]
  #v(8pt)
  #text(size:16pt,fill:rgb("#ffcf79"))[$subtitle$]
]
#v(12pt)
#text(font:sans,size:19pt)[$for(author)$$author$$endfor$]
#v(1fr)
#rule()
#text(font:sans,size:11pt)[
  *$firstpair-publisher$* #h(1fr) #link("https://firstpair.press")[firstpair.press] \
  Version $firstpair-version$ \
  Source commit #text(font:mono,size:9pt)[$firstpair-commit$]
]
#v(32pt)
#pagebreak()
#{
  set text(size:11pt)
  set par(leading:.55em,spacing:1.15em)
  show outline.entry.where(level:1): set text(weight:"bold",font:sans)
  outline(depth:1)
}
$body$
