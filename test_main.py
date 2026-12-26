import re
import unittest

from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_gate_and_required_parts(self):
        self.assertTrue(1 <= len(ENTRY) <= 1000)
        for note in (
            "black coffee", "vanilla", "jasmine", "orange blossom",
            "pear", "pink pepper", "patchouli", "cedar",
        ):
            self.assertIn(note, ENTRY.lower())
        grams = [float(g) for g in re.findall(r"(\d+\.\d+) g", ENTRY)]
        self.assertEqual(len(grams), 9)
        self.assertAlmostEqual(sum(grams), 30.0, places=2)
        for part in ("Mix:", "Macerate 14 days", "cure 14 more days", "Patch test:"):
            self.assertIn(part, ENTRY)


if __name__ == "__main__":
    unittest.main()
