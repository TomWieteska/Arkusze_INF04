from rzymskie import na_rzymskie, na_arabskie


def main():
    tekst = input("Podaj liczbę całkowitą (1-3999): ")
    try:
        liczba = int(tekst)
    except ValueError:
        liczba = 0
    zapis = na_rzymskie(liczba)
    if zapis == "":
        print("Liczba spoza zakresu 1-3999 lub niepoprawne dane")
    else:
        print("Zapis rzymski:", zapis)

    napis = input("Podaj zapis rzymski (wielkie litery): ")
    wartosc = na_arabskie(napis)
    if wartosc == -1:
        print("Niepoprawny zapis rzymski")
    else:
        print("Wartość liczbowa:", wartosc)


if __name__ == "__main__":
    main()
