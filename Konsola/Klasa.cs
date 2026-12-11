using System;
using System.Collections.Generic;
using System.Collections.ObjectModel;
using System.Text;

namespace Konsola
{
    public class Klasa
    {
        private List<Uczen> _uczniowie;

        public Klasa(string fileName)
        {
            var filePath = Path.Combine(AppDomain.CurrentDomain.BaseDirectory,"Dane", fileName);
            _uczniowie = new List<Uczen>();

            using (var reader = new StreamReader(filePath))
            {
                string? line;
                while ((line = reader.ReadLine()) != null)
                {
                    string[] parts = line.Split(';');
                    _uczniowie.Add(
                           new Uczen(
                               parts[0], // imie
                               parts[1], // nazwisko
                           int.Parse(parts[2]), // ocenaMatematyka
                           int.Parse(parts[3]), // ocenaPolski
                           int.Parse(parts[4])));//ocenaAngielski
                }
            }
        }      
               
        public List<Uczen> Uczniowie
        {
            get { return _uczniowie; }
        }
        public List<Uczen> UczniowieZagrozeni()
        { 
            var zagrozeni = new List<Uczen>();
            foreach (var uczen in _uczniowie)
            {
                if (uczen.CzyZagrozony())
                {
                    zagrozeni.Add(uczen);
                }
            }

            return zagrozeni;

        }
            

        public void WyswietlUczniów()
        {
            foreach(var uczen in _uczniowie)
            {
                uczen.WyswietlDaneUcznia();
            }
        }
    }
}
