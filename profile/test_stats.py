import unittest
from datetime import date, timedelta

from stats import grid, language_shares, longest_streak, parse_calendar


def page(counts):
    start, html = date(2025, 1, 5), ""
    for i, n in enumerate(counts):
        tip = f"{n:,} contributions on x." if n else "No contributions on x."
        html += (f'<td data-date="{start + timedelta(i)}" id="d{i}" data-level="{int(n > 0)}"></td>'
                 f'<tool-tip id="t{i}" for="d{i}">{tip}</tool-tip>')
    return html


class StatsTest(unittest.TestCase):
    def test_reads_counts(self):
        days = parse_calendar(page([0, 3, 1200] + [0] * 362))
        self.assertEqual([n for _, n, _ in days[:3]], [0, 3, 1200])

    def test_rejects_changed_page(self):
        with self.assertRaises(ValueError):
            parse_calendar("<html></html>")

    def test_streak(self):
        self.assertEqual(longest_streak([(None, n, 0) for n in (1, 1, 0, 2, 1, 4, 0)]), 3)

    def test_language_shares(self):
        self.assertEqual(language_shares({"A": 3, "B": 1}), [("A", 0.75), ("B", 0.25)])
        self.assertEqual(language_shares({}), [])

    def test_grid_starts_on_sunday(self):
        cells = list(grid([(date(2025, 1, 5), 0, 0), (date(2025, 1, 12), 0, 0)]))
        self.assertEqual([c[3:] for c in cells], [(0, 0), (1, 0)])


if __name__ == "__main__":
    unittest.main()
