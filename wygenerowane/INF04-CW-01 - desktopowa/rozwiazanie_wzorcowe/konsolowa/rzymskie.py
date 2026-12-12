"""Funkcje do zamiany liczb arabskich na rzymskie i odwrotnie."""

WARTOSCI = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
SYMBOLE = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

WARTOSC_ZNAKU = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def na_rzymskie(liczba):
    """
    Funkcja: na_rzymskie
    Opis: zamienia liczbę całkowitą z zakresu 1-3999 na zapis rzymski
    Parametry: liczba (int) - liczba do zamiany
    Zwraca: str - zapis rzymski lub pusty napis, gdy liczba jest spoza zakresu
    Autor: 000000
    """
    if liczba < 1 or liczba > 3999:
        return ""

    wynik = ""
    for indeks in range(len(WARTOSCI)):
        while liczba >= WARTOSCI[indeks]:
            wynik += SYMBOLE[indeks]
            liczba -= WARTOSCI[indeks]
    return wynik


def na_arabskie(zapis):
    """
    Funkcja: na_arabskie
    Opis: zamienia zapis rzymski (wielkie litery) na liczbę całkowitą
    Parametry: zapis (str) - zapis rzymski
    Zwraca: int - wartość liczbowa lub -1, gdy napis jest pusty albo zawiera niedozwolony znak
    Autor: 000000
    """
    if zapis == "":
        return -1

    for znak in zapis:
        if znak not in WARTOSC_ZNAKU:
            return -1

    suma = 0
    for indeks in range(len(zapis)):
        biezaca = WARTOSC_ZNAKU[zapis[indeks]]
        if indeks + 1 < len(zapis) and biezaca < WARTOSC_ZNAKU[zapis[indeks + 1]]:
            suma -= biezaca
        else:
            suma += biezaca
    return suma
