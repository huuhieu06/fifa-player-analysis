import sys
import unittest
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

import main


class MainTests(unittest.TestCase):
    def setUp(self) -> None:
        self.df = pd.DataFrame(
            [
                {"Name": "A", "Overall": 80, "Nationality": "Vietnam"},
                {"Name": "B", "Overall": 90, "Nationality": "Vietnam"},
                {"Name": "C", "Overall": 85, "Nationality": "Japan"},
            ]
        )

    def test_load_data(self) -> None:
        df = main.load_data()
        self.assertFalse(df.empty)

    def test_top_players(self) -> None:
        top2 = main.top_players(self.df, 2)
        self.assertEqual(top2["Name"].tolist(), ["B", "C"])

    def test_vietnamese_players(self) -> None:
        vietnamese = main.vietnamese_players(self.df)
        self.assertEqual(vietnamese["Name"].tolist(), ["A", "B"])


if __name__ == "__main__":
    unittest.main()
