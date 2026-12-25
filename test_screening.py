import unittest
from io import StringIO
from screening import summarize


class ScreeningTests(unittest.TestCase):
    def run_csv(self, rows):
        return summarize(StringIO("id,decision,reason\n" + rows))

    def test_counts(self):
        counts, reasons = self.run_csv("1,Include,\n2,exclude,\n3,,\n4,maybe,")
        self.assertEqual(counts, dict(include=1, exclude=1, pending=1, maybe=1))
        self.assertEqual(reasons, {"Unspecified": 1})

    def test_invalid_rows(self):
        for rows in ["1,maybe,\n1,include,", ",exclude,", "1,yes,"]:
            with self.assertRaises(ValueError):
                self.run_csv(rows)

    def test_header_only(self):
        self.assertEqual(self.run_csv(""), ({}, {}))
