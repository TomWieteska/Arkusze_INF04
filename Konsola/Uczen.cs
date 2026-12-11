using System;
using System.Collections.Generic;
using System.Text;

namespace Konsola
{
    public class Uczen
    {
        private string _imie;
        private string _nazwisko;
        private int _ocenaMatematyka;
        private int _ocenaPolski;
        private int _ocenaAngielski;

        public string Imie
        {
            get { return _imie; }
        }
        public string Nazwisko
        {
            get { return _nazwisko; }
        }
        public double Srednia
        {
            get { return Math.Round(ObliczSrednia(), 2); }
        }

        public Uczen(string imie, string nazwisko, int ocenaMatematyka, int ocenaPolski, int ocenaAngielski)
        {
            _imie = imie;
            _nazwisko = nazwisko;
            _ocenaMatematyka = ocenaMatematyka;
            _ocenaPolski = ocenaPolski;
            _ocenaAngielski = ocenaAngielski;
        }

        public double ObliczSrednia()
        {
            return (_ocenaMatematyka + _ocenaPolski + _ocenaAngielski) / 3.0;
        }
        public bool CzyZagrozony()
        {
            if(_ocenaMatematyka == 1 || _ocenaPolski == 1 || _ocenaAngielski ==1)
            {
                return true;
            }

            return false;

        }

        public void WyswietlDaneUcznia()
        {
            Console.WriteLine($"{_imie} {_nazwisko} | Średnia: {ObliczSrednia():F2}");
        }
    }
}
