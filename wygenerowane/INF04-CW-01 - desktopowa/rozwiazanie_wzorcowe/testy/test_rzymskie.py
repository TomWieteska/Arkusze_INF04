import sys
import unittest

sys.path.insert(0, "../konsolowa")
from rzymskie import na_rzymskie, na_arabskie


class TestRzymskie(unittest.TestCase):
    def test_zamiana_1994_na_rzymskie_z_odejmowaniem(self):
        self.assertEqual("MCMXCIV", na_rzymskie(1994))

    def test_zamiana_gornej_granicy_zakresu(self):
        self.assertEqual("MMMCMXCIX", na_rzymskie(3999))

    def test_liczba_4000_poza_zakresem_zwraca_pusty_napis(self):
        self.assertEqual("", na_rzymskie(4000))

    def test_zamiana_zapisu_xlii_na_arabskie(self):
        self.assertEqual(42, na_arabskie("XLII"))

    def test_niedozwolony_znak_zwraca_minus_jeden(self):
        self.assertEqual(-1, na_arabskie("XAI"))


if __name__ == "__main__":
    unittest.main()
