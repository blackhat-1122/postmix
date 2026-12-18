import unittest
from datetime import date
from postmix import plan, safe


class Tests(unittest.TestCase):
    def setUp(self):
        self.start = date(2028, 2, 28)
        self.bank = dict(brand="A", ideas=[
            dict(brand="A", kind=k, hook=f"{k} {i}", format="reel")
            for k in ("brand", "product") for i in range(31)])

    def test_ratios(self):
        for days in range(1, 32):
            for p in range(101):
                rows = plan(self.bank, self.start, days, p)
                self.assertEqual(len(rows), days)
                self.assertEqual(sum(r["kind"] == "product" for r in rows),
                                 (days*p + 50)//100)

    def test_dates_and_spacing(self):
        rows = plan(self.bank, self.start)
        self.assertEqual(rows[1]["date"], "2028-02-29")
        self.assertEqual([i for i,r in enumerate(rows,1) if r["kind"]=="product"], list(range(5,31,5)))

    def test_invalid(self):
        for key, value in [("brand","B"), ("hook"," BRAND  1 "), ("kind","ad"), ("format",None)]:
            item = self.bank["ideas"][0]
            old = item[key]
            item[key] = value
            with self.assertRaises(ValueError):
                plan(self.bank, self.start)
            item[key] = old

    def test_shortage(self):
        with self.assertRaisesRegex(ValueError, "Need 32"):
            plan(self.bank, self.start, 32, 0)

    def test_sheet(self):
        self.assertEqual(safe(" =1"), "' =1")
