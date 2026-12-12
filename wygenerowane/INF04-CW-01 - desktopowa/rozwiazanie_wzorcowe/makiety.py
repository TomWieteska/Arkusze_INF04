from PIL import Image, ImageDraw, ImageFont
S=1.5
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def f(sz,b=False): return ImageFont.truetype(FB if b else F,int(sz*S))
def P(v): return int(v*S)
def okno(wynik=None, kolor=None, tryb=1, pole="", hist=()):
    W,H=420,390
    im=Image.new("RGB",(P(W),P(H+28)),"#FFF8DC"); d=ImageDraw.Draw(im)
    d.rectangle([0,0,P(W),P(28)],fill="#3B4252")
    d.text((P(10),P(6)),"Konwerter liczb. Wykonał 000000",font=f(11),fill="white")
    for i,x in enumerate((W-60,W-40,W-20)): d.ellipse([P(x),P(8),P(x+12),P(20)],outline="white")
    y0=28
    d.text((P(W/2),P(y0+22)),"Liczby rzymskie",font=f(16,True),fill="#8B4513",anchor="mm")
    for i,t in enumerate(("Arabskie → rzymskie","Rzymskie → arabskie")):
        cy=y0+55+i*24
        d.ellipse([P(30),P(cy-7),P(44),P(cy+7)],fill="white",outline="#555")
        if tryb==i+1: d.ellipse([P(34),P(cy-3),P(40),P(cy+3)],fill="black")
        d.text((P(52),P(cy)),t,font=f(11),fill="black",anchor="lm")
    d.text((P(30),P(y0+112)),"Wpisz dane:",font=f(11),fill="black",anchor="lm")
    d.rectangle([P(30),P(y0+124),P(240),P(y0+148)],fill="white",outline="#888")
    d.text((P(36),P(y0+136)),pole,font=f(11),fill="black",anchor="lm")
    d.rectangle([P(165),P(y0+160),P(255),P(y0+188)],fill="#F5DEB3",outline="#888")
    d.text((P(210),P(y0+174)),"Przelicz",font=f(11),fill="black",anchor="mm")
    if wynik: d.text((P(W/2),P(y0+207)),wynik,font=f(12,True),fill=kolor,anchor="mm")
    d.text((P(30),P(y0+235)),"Historia przeliczeń:",font=f(11),fill="black",anchor="lm")
    d.rectangle([P(30),P(y0+245),P(390),P(y0+320)],fill="white",outline="#888")
    for i,t in enumerate(hist): d.text((P(36),P(y0+257+i*16)),t,font=f(11),fill="black",anchor="lm")
    d.rectangle([P(135),P(y0+332),P(285),P(y0+358)],fill="#F5DEB3",outline="#888")
    d.text((P(210),P(y0+345)),"Wyczyść historię",font=f(11),fill="black",anchor="mm")
    d.rectangle([0,0,P(W)-1,P(H+28)-1],outline="#666")
    return im
okno().save("zrzuty/makieta1.png")
okno("Wynik: 42","#006400",2,"XLII",("1994 = MCMXCIV","XLII = 42")).save("zrzuty/makieta2.png")
okno("Błędne dane","#DC143C",1,"abc",("1994 = MCMXCIV","XLII = 42")).save("zrzuty/makieta3.png")
