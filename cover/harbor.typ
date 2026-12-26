#let navy = rgb("#102c39")
#let red = rgb("#d34530")
#let cream = rgb("#fff1cd")
#let teal = rgb("#077877")
#let gold = rgb("#ffbc54")
#let mist = rgb("#91c4ad")
#let sans = "Avenir Next"
#let at(x,y,body) = place(top+left, dx:x*1pt, dy:y*1pt, body)
#let bar(x,y,w,h,c) = at(x,y,rect(width:w*1pt,height:h*1pt,fill:c,stroke:none))
#let sun(x,y,r,c) = at(x - r,y - r,circle(radius:r*1pt,fill:c,stroke:none))
#let shape(c,..pts) = at(0,0,polygon(fill:c,stroke:none,..pts.pos().map(p=> (p.at(0)*1pt,p.at(1)*1pt))))
#let lineart(c,w,..pts) = at(0,0,polygon(fill:none,stroke:w*1pt+c, ..pts.pos().map(p=> (p.at(0)*1pt,p.at(1)*1pt))))
#let printat(x,y,size,c,words,weight:"bold",face:sans,track:0)=at(x,y,text(font:face,fill:c,size:size*1pt,weight:weight,tracking:track*1pt,words))
#let harbor() = block(width:504pt,height:368pt,clip:true,fill:cream)[
  #sun(323,161,125,red)
  #for i in range(6) { bar(138,105+i*20,325,0.6+i*.53,cream) }
  #shape(mist,(0,146),(58,121),(107,148),(178,156),(231,183),(290,182),(401,165),(504,103),(504,280),(0,280))
  #shape(teal,(0,181),(53,171),(90,199),(154,202),(268,235),(321,223),(390,197),(449,182),(504,175),(504,280),(0,280))
  #shape(navy,(0,211),(85,227),(147,249),(303,251),(423,231),(504,208),(504,278),(0,278))
  #bar(0,252,504,116,teal)
  #for i in range(12) {
    let dx = calc.rem(i*29,54)
    bar(187+dx,254+i*9,187 - dx*1.3,3.8,gold)
    bar(89 - dx,255+i*9,67 - dx*.7,1.9,mist)
    bar(426+dx,259+i*9,63,2.2,mist)
  }
  #for i in range(6) {
    let x = 18+i*85
    shape(navy,(x,348),(x+37,337),(x+89,348),(x+89,377),(x,377))
  }
  #bar(0,347,504,21,navy)
  #for (x,y,k) in ((72,67,1),(117,46,.65),(144,75,.44)) {
    shape(navy,(x - 27*k,y - 9*k),(x - 11*k,y - 7*k),(x,y),(x+10*k,y - 9*k),(x+23*k,y - 13*k),(x+10*k,y - 5*k),(x,y+5*k),(x - 11*k,y - 3*k))
  }
  #bar(239,58,3,142,navy)
  #shape(navy,(239,58),(207,59),(239,70))
  #bar(224,80,33,2.5,navy)
  #bar(168,99,25,53,navy)
  #bar(168,106,25,9,red)
  #shape(navy,(274,153),(269,103),(360,103),(350,153))
  #shape(cream,(279,148),(274,109),(354,109),(346,148))
  #bar(261,99,103,6,navy)
  #for i in range(4) {bar(282+i*16,115,12,17,navy)}
  #bar(103,143,283,96,navy)
  #bar(111,149,267,87,cream)
  #bar(93,140,304,7,navy)
  #for i in range(12) {bar(120+i*21,156,15,17,navy)}
  #bar(78,179,337,62,navy)
  #bar(85,185,324,51,cream)
  #for i in range(9) {bar(99+i*34,193,23,28,navy)}
  #for x in (108,142,176,312,346) {
    sun(x+3,203,4.8,gold)
    sun(x+3,219,8,gold)
  }
  #shape(navy,(41,221),(365,221),(467,207),(422,267),(94,267))
  #shape(red,(74,249),(432,249),(416,267),(94,267))
  #for x in (100,118,136,154,172) {sun(x,235,3.1,cream)}
  #printat(337,228,12,cream,[BRATTLE],track:2)
  #for i in range(5) {
    let x = i*61
    shape(cream,(x,264),(x+34,260),(x+55,265),(x+64,263),(x+52,269),(x+34,265))
  }
  #shape(cream,(302,266),(392,264),(433,254),(462,257),(498,250),(459,263),(431,261),(402,269))
  #shape(navy,(0,294),(160,281),(380,283),(211,290))
  #shape(navy,(291,304),(504,290),(504,296))
]
