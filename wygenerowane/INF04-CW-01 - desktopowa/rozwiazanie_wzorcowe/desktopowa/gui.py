import sys
import tkinter as tk

sys.path.insert(0, "../konsolowa")
from rzymskie import na_rzymskie, na_arabskie

NUMER_ZDAJACEGO = "000000"


class Okno:
    def __init__(self, glowne):
        self.glowne = glowne
        glowne.title("Konwerter liczb. Wykonał " + NUMER_ZDAJACEGO)
        glowne.geometry("420x390")
        glowne.resizable(False, False)
        glowne.configure(bg="#FFF8DC")

        tk.Label(glowne, text="Liczby rzymskie", font=("DejaVu Sans", 16, "bold"),
                 fg="#8B4513", bg="#FFF8DC").pack(pady=8)

        self.tryb = tk.IntVar(value=1)
        tk.Radiobutton(glowne, text="Arabskie → rzymskie", variable=self.tryb, value=1,
                       bg="#FFF8DC", activebackground="#FFF8DC").pack(anchor="w", padx=30)
        tk.Radiobutton(glowne, text="Rzymskie → arabskie", variable=self.tryb, value=2,
                       bg="#FFF8DC", activebackground="#FFF8DC").pack(anchor="w", padx=30)

        tk.Label(glowne, text="Wpisz dane:", bg="#FFF8DC").pack(anchor="w", padx=30, pady=(8, 0))
        self.pole = tk.Entry(glowne, width=30)
        self.pole.pack(padx=30, anchor="w")

        tk.Button(glowne, text="Przelicz", bg="#F5DEB3", command=self.przelicz).pack(pady=8)
        self.wynik = tk.Label(glowne, text="", font=("DejaVu Sans", 12, "bold"), bg="#FFF8DC")
        self.wynik.pack()

        tk.Label(glowne, text="Historia przeliczeń:", bg="#FFF8DC").pack(anchor="w", padx=30)
        self.historia = tk.Listbox(glowne, width=40, height=6, bg="white")
        self.historia.pack(padx=30)
        tk.Button(glowne, text="Wyczyść historię", bg="#F5DEB3",
                  command=self.wyczysc).pack(pady=8)

    def przelicz(self):
        dane = self.pole.get().strip()
        if self.tryb.get() == 1:
            try:
                wynik = na_rzymskie(int(dane))
            except ValueError:
                wynik = ""
            wpis = dane + " = " + wynik
        else:
            liczba = na_arabskie(dane)
            wynik = "" if liczba == -1 else str(liczba)
            wpis = dane + " = " + wynik
        if wynik == "":
            self.wynik.config(text="Błędne dane", fg="#DC143C")
        else:
            self.wynik.config(text="Wynik: " + wynik, fg="#006400")
            self.historia.insert(tk.END, wpis)

    def wyczysc(self):
        self.historia.delete(0, tk.END)
        self.wynik.config(text="")


if __name__ == "__main__":
    korzen = tk.Tk()
    Okno(korzen)
    korzen.mainloop()
