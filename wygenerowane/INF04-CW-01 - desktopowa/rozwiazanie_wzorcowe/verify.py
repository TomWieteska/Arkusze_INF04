import re, sys, subprocess, importlib, types, unittest, io
sys.path.insert(0, "konsolowa")
import rzymskie as r

# 1. niezależny wzorzec: regex poprawnej liczby rzymskiej + inna metoda wyliczenia wartości
poprawna = re.compile(r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$")
def oracle2(n):  # cyfra po cyfrze
    tys = ["","M","MM","MMM"]; set_ = ["","C","CC","CCC","CD","D","DC","DCC","DCCC","CM"]
    dzi = ["","X","XX","XXX","XL","L","LX","LXX","LXXX","XC"]; jed = ["","I","II","III","IV","V","VI","VII","VIII","IX"]
    return tys[n//1000]+set_[n//100%10]+dzi[n//10%10]+jed[n%10]
bad = [n for n in range(1,4000) if r.na_rzymskie(n)!=oracle2(n) or not poprawna.match(r.na_rzymskie(n)) or r.na_arabskie(r.na_rzymskie(n))!=n]
print("1..3999 zgodność z wzorcem niezależnym i round-trip, błędy:", len(bad))
print("poza zakresem:", [r.na_rzymskie(x) for x in (-5,0,4000,10**6)])
print("niepoprawne:", [r.na_arabskie(x) for x in ("", "XAI", "xli", "12", "X I")])

# 2. testy mutacyjne
src = open("konsolowa/rzymskie.py", encoding="utf-8").read()
mutacje = {
 "brak odejmowania w na_arabskie": src.replace("suma -= biezaca","suma += biezaca"),
 "zła granica 3999->4000": src.replace("liczba > 3999","liczba > 4000"),
 "zła granica dolna": src.replace("liczba < 1","liczba < 0"),
 "brak 900 (CM)": src.replace('900, ','').replace('"CM", ',''),
 "walidacja znaku usunięta": src.replace("if znak not in WARTOSC_ZNAKU:\n            return -1","pass"),
}
for nazwa, kod in mutacje.items():
    m = types.ModuleType("rzymskie"); 
    try:
        exec(kod, m.__dict__)
    except Exception as e:
        print("mutacja",nazwa,"-> błąd wykonania",e); continue
    sys.modules["rzymskie"] = m
    sys.path.insert(0,"testy")
    import test_rzymskie; importlib.reload(test_rzymskie)
    wynik = unittest.TextTestRunner(stream=io.StringIO()).run(unittest.defaultTestLoader.loadTestsFromModule(test_rzymskie))
    print(f"mutacja '{nazwa}': testy wykryły = {not wynik.wasSuccessful()} (niepowodzeń/błędów: {len(wynik.failures)+len(wynik.errors)})")

print('Uwaga: mutacja "zła granica dolna" (liczba < 0 zamiast < 1) jest równoważna - dla 0 pętla nie dopisuje symboli i wynik to tak samo pusty napis; testu nie da się na niej oprzeć.')
