#let ink = rgb("#03263d")
#let sea = rgb("#066964")
#let clay = rgb("#ad3826")
#let mist = rgb("#eff6f4")
#let sand = rgb("#fcf2ea")
#let sans = "Avenir Next"
#let mono = ("Menlo", "STIX Two Math")
#let label(s) = text(font: sans, weight: "bold", size: 8.8pt, tracking: 1.1pt, s)
#let rule() = line(length: 100%, stroke: .6pt + rgb("#aec7c1"))
// Pandoc may break a long title into lines.
#let title = "$title$".replace(regex("\s+"), " ")
#set document(title: title, author: "$for(author)$$author$$sep$, $endfor$")
#set page(width: 8.5in, height: 12.75in, margin: (x: 78pt, top: 70pt, bottom: 64pt),
  header: context if counter(page).get().first() > 1 [
    #text(fill: clay)[#label("WHITE PAPER")] #h(1fr) #text(fill: sea)[#label(upper(title))]
    #v(-5pt)
    #rule()
  ],
  footer: context if counter(page).get().first() > 1 [
    #rule()
    #v(-5pt)
    #text(font: sans, size: 9pt)[First Pair Press #h(1fr) #counter(page).display("1")]
  ])
#set text(font: ("STIX Two Text", "STIX Two Math", "Menlo"), size: 12.2pt, fill: ink, lang: "en")
#set par(leading: .58em, spacing: 1em)
#set list(indent: 3pt, spacing: 7pt)
#set enum(indent: 3pt, spacing: 7pt)
#show link: set text(fill: sea)
#show heading: set text(font: sans, weight: "bold")
#show heading: set block(sticky: true)
#show heading.where(level: 1): set text(size: 21pt, tracking: -.3pt)
#show heading.where(level: 1): set block(above: 1.9em, below: .85em)
#show heading.where(level: 2): set text(size: 14pt, fill: sea)
#show heading.where(level: 2): set block(above: 1.6em, below: .8em)
#show raw: set text(font: mono, size: 1.08em, fill: ink)
#show raw.where(block: false): it => box(it)
#show raw.where(block: true): it => block(width: 100%, inset: (x: 12pt, y: 10pt), fill: mist, stroke: (left: 2pt + sea), breakable: false)[
  #set par(leading: .45em)
  #set text(size: 8.9pt)
  #it
]
#show quote.where(block: true): it => block(width: 100%, inset: (x: 18pt, y: 15pt), fill: sand, stroke: (left: 3pt + clay), breakable: false)[
  #set text(font: sans, size: 13pt)
  #set par(leading: .62em)
  #it.body
]
#set table(inset: (x: 7pt, y: 6.5pt), stroke: none, fill: (x, y) => if y == 0 { ink } else if calc.odd(y) { mist } else { white })
#show table: set text(font: sans, size: 10pt)
#show table: set par(leading: .5em)
// The first column stays on the left, also where the table itself is centered.
#show table: set align(left)
#show table.cell.where(y: 0): set text(fill: white, weight: "bold")
#show table.cell: set block(breakable: false)
#set figure(numbering: none)
#show figure: set block(breakable: false)
// A pair of rows with the same linked covers and labels as the reader.
#let casebooks(..books) = block(breakable: false, above: 1.3em, below: 1.3em, width: 100%)[
  #set text(font: sans, size: 10pt)
  #set align(center)
  #grid(columns: (1fr, 1fr), row-gutter: 16pt, ..books.pos())
]
// A narrow picture to the right of the text that it belongs to.
#let beside(picture, body) = block(breakable: false, above: 1.2em, below: 1.2em, grid(columns: (1fr, 1.7in), column-gutter: 20pt, body, {
  show figure.caption: set text(font: sans, size: 9pt)
  show figure.caption: set par(leading: .45em)
  show figure.caption: it => align(left, it.body)
  picture
}))
#text(fill: clay)[#label("FIRST PAIR  /  WHITE PAPER")]
#v(12pt)
$if(artwork)$
$artwork$
#v(10pt)
$endif$
#text(font: sans, size: 40pt, weight: "bold", tracking: -1pt)[#title]
#v(-14pt)
#block(width: 88%)[#set par(leading: .4em); #text(font: sans, size: 17pt, fill: sea)[$subtitle$]]
#v(8pt)
#text(font: sans, size: 12pt)[$for(author)$$author$$sep$, $endfor$ #h(6pt) · #h(6pt) $date$]
#v(20pt)
#rule()
#v(6pt)
#{
  set text(font: sans, size: 11pt)
  set par(leading: .5em, spacing: .8em)
  outline(title: none, depth: 1)
}
#v(1fr)
#rule()
#text(font: sans, size: 10pt)[
  *$firstpair-publisher$* #h(1fr) #link("$firstpair-publisher-url$")[firstpair.press] \
  Version $firstpair-version$ \
  Source commit #text(font: mono, size: 8.4pt)[$firstpair-commit$]
]
#pagebreak()
$body$
