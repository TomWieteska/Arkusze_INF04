import sys, tkinter as tk, subprocess, time
sys.path.insert(0,"desktopowa"); sys.path.insert(0,"konsolowa")
import gui
from PIL import ImageGrab
root = tk.Tk(); o = gui.Okno(root); root.geometry("+40+40"); root.update()
def snap(n):
    root.update_idletasks(); root.update(); time.sleep(0.4); root.update()
    x,y,w,h = root.winfo_rootx(), root.winfo_rooty(), root.winfo_width(), root.winfo_height()
    ImageGrab.grab(bbox=(x,y,x+w,y+h)).save(f"zrzuty/obraz{n}.png")
def wpisz(t):
    o.pole.delete(0,tk.END); o.pole.insert(0,t)
# stan początkowy
assert o.tryb.get()==1 and o.historia.size()==0 and o.wynik.cget("text")=="" and root.title().endswith("000000")
snap(1)
wpisz("1994"); o.przelicz(); assert o.wynik.cget("text")=="Wynik: MCMXCIV" and o.historia.get(0)=="1994 = MCMXCIV"
o.tryb.set(2); wpisz("XLII"); o.przelicz(); assert o.wynik.cget("text")=="Wynik: 42" and o.historia.get(1)=="XLII = 42" and o.historia.size()==2
snap(2)
o.tryb.set(1); wpisz("abc"); o.przelicz(); assert o.wynik.cget("text")=="Błędne dane" and o.wynik.cget("fg")=="#DC143C" and o.historia.size()==2
wpisz("4000"); o.przelicz(); assert o.wynik.cget("text")=="Błędne dane" and o.historia.size()==2
o.tryb.set(2); wpisz("xli"); o.przelicz(); assert o.wynik.cget("text")=="Błędne dane"
o.tryb.set(1); wpisz("abc"); o.przelicz(); snap(3)
o.wyczysc(); assert o.historia.size()==0 and o.wynik.cget("text")==""
print("GUI: wszystkie asercje scenariuszy OK; bg=",root.cget("bg"), "resizable=",root.resizable())
