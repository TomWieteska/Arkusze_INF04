
using Konsola;

Klasa klasa = new Klasa("uczniowie.txt");
Console.WriteLine("******Wszyscy uczniowie:");
klasa.WyswietlUczniów();
Console.WriteLine("******Uczniowie zagrożeni:");

List<Uczen> zagrozeni = klasa.UczniowieZagrozeni();

foreach (var uczen in zagrozeni)
{
    uczen.WyswietlDaneUcznia();
}
