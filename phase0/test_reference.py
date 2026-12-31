"""Small independent checks for the synthetic discovery exercises."""
import csv
import unittest
from collections import Counter
from pathlib import Path

from openpyxl import load_workbook

HERE = Path(__file__).parent


class Reference(unittest.TestCase):
    def setUp(self):
        with (HERE / "survey.csv").open(encoding="utf-8", newline="") as source:
            self.rows = list(csv.reader(source))[1:]
        # The fixture owner approves removal of this exact duplicate only.
        self.assertEqual(self.rows[1], self.rows[2])
        self.assertEqual(self.rows[2][0], "002")
        self.kept = self.rows[:2] + self.rows[3:]

    def test_categories(self):
        self.assertEqual((len(self.rows), len(self.kept)), (6, 5))
        self.assertEqual(Counter(r[1].strip().title() for r in self.kept),
                         {"Lagos": 3, "Ibadan": 2})

    def test_denominators_and_undo(self):
        for rows, expected in [(self.kept, (3, 4, 75)), (self.rows, (4, 5, 80))]:
            valid = [r[2] for r in rows if r[2]]
            yes = valid.count("Yes")
            self.assertEqual((yes, len(valid), 100 * yes / len(valid)), expected)

    def test_reconciliation(self):
        book = load_workbook(HERE / "sales.xlsx", read_only=True)
        try:
            monthly = Counter()
            for _, day, amount in book["Orders"].iter_rows(min_row=2, values_only=True):
                monthly[day[:7]] += amount
            check = dict(book["Summary"].iter_rows(min_row=2, values_only=True))
            self.assertEqual(dict(monthly), check)
            self.assertEqual(check, {"2026-01": 1000, "2026-02": 1200})
            self.assertEqual(sum(monthly.values()), 2200)
            self.assertEqual(100 * (monthly["2026-02"] - monthly["2026-01"])
                             / monthly["2026-01"], 20)
        finally:
            book.close()
