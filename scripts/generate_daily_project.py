#!/usr/bin/env python3
"""Generate one small, tested AliceAI learning project for the current UTC date."""
import os
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
TODAY = datetime.now(ZoneInfo("Asia/Manila")).date()
PROJECTS = [
    {
        "slug": "word-garden", "title": "Word Garden", "track": "Python · text processing",
        "summary": "Count words, characters, and the most common words in a little piece of text.",
        "goals": ["Normalize text", "Use dictionaries and collections", "Write testable functions"],
        "code": '''from collections import Counter
import re

def analyze_text(text: str) -> dict:
    words = re.findall(r"[a-zA-Z']+", text.lower())
    counts = Counter(words)
    return {"characters": len(text), "words": len(words),
            "unique_words": len(counts), "most_common": counts.most_common(3)}

if __name__ == "__main__":
    print(analyze_text(input("Plant some words: ")))
''',
        "tests": '''import unittest
from main import analyze_text
class Tests(unittest.TestCase):
    def test_word_counts(self):
        result = analyze_text("Rose rose Lily")
        self.assertEqual(result["words"], 3)
        self.assertEqual(result["unique_words"], 2)
    def test_empty_text(self):
        self.assertEqual(analyze_text("")["words"], 0)
if __name__ == "__main__":
    unittest.main()
''',
    },
    {
        "slug": "tip-sprout", "title": "Tip Sprout", "track": "Python · everyday maths",
        "summary": "Calculate a tip and split a bill fairly between friends.",
        "goals": ["Create reusable functions", "Validate inputs", "Practice numeric calculations"],
        "code": '''def calculate_split(bill: float, tip_percent: float, people: int) -> float:
    if bill < 0 or tip_percent < 0:
        raise ValueError("Bill and tip cannot be negative.")
    if people < 1:
        raise ValueError("There must be at least one person.")
    return round(bill * (1 + tip_percent / 100) / people, 2)
if __name__ == "__main__":
    bill = float(input("Bill amount: "))
    tip = float(input("Tip percentage: "))
    people = int(input("Number of people: "))
    print(f"Each person pays: {calculate_split(bill, tip, people):.2f}")
''',
        "tests": '''import unittest
from main import calculate_split
class Tests(unittest.TestCase):
    def test_split(self):
        self.assertEqual(calculate_split(100, 10, 2), 55.0)
    def test_zero_people(self):
        with self.assertRaises(ValueError):
            calculate_split(50, 10, 0)
if __name__ == "__main__":
    unittest.main()
''',
    },
    {
        "slug": "pocket-petal", "title": "Pocket Petal", "track": "Python · data summaries",
        "summary": "Group small expenses by category and calculate the totals.",
        "goals": ["Aggregate records", "Use dictionaries", "Validate numeric data"],
        "code": '''def summarize_expenses(expenses: list[dict]) -> dict:
    totals = {}
    for item in expenses:
        category = item["category"].strip().title()
        amount = float(item["amount"])
        if amount < 0:
            raise ValueError("Expense amounts cannot be negative.")
        totals[category] = round(totals.get(category, 0) + amount, 2)
    return totals
if __name__ == "__main__":
    sample = [{"category": "food", "amount": 120},
              {"category": "books", "amount": 250},
              {"category": "food", "amount": 80}]
    print(summarize_expenses(sample))
''',
        "tests": '''import unittest
from main import summarize_expenses
class Tests(unittest.TestCase):
    def test_groups_categories(self):
        data = [{"category": "food", "amount": 10}, {"category": "Food", "amount": 5}]
        self.assertEqual(summarize_expenses(data), {"Food": 15.0})
    def test_negative_expense(self):
        with self.assertRaises(ValueError):
            summarize_expenses([{"category": "oops", "amount": -1}])
if __name__ == "__main__":
    unittest.main()
''',
    },
    {
        "slug": "tiny-recommender", "title": "Tiny Recommender", "track": "Python · beginner AI concepts",
        "summary": "Rank books by how many interests they share with a reader.",
        "goals": ["Represent data with sets", "Compare feature overlap", "Sort ranked results"],
        "code": '''def recommend(preferences: set[str], items: dict[str, set[str]]) -> list[tuple[str, int]]:
    ranked = [(name, len(preferences & tags)) for name, tags in items.items()]
    return sorted(ranked, key=lambda pair: (-pair[1], pair[0]))
if __name__ == "__main__":
    interests = {"fantasy", "mystery"}
    books = {"Moonlit Library": {"fantasy", "magic"},
             "The Quiet Clue": {"mystery", "crime"},
             "Garden Notes": {"nature", "poetry"}}
    print(recommend(interests, books))
''',
        "tests": '''import unittest
from main import recommend
class Tests(unittest.TestCase):
    def test_ranks_matches(self):
        result = recommend({"tea", "cats"}, {"A": {"tea"}, "B": {"tea", "cats"}})
        self.assertEqual(result[0], ("B", 2))
if __name__ == "__main__":
    unittest.main()
''',
    },
]

def main():
    project = PROJECTS[TODAY.toordinal() % len(PROJECTS)]
    folder = ROOT / "projects" / f"{TODAY.isoformat()}-{project['slug']}"
    if folder.exists():
        print(f"project_path=projects/{folder.name}")
        return
    folder.mkdir(parents=True)
    goals = "\n".join(f"- {goal}" for goal in project["goals"])
    guide = (
        f"# {project['title']} 🌷\n\n"
        f"**Date:** {TODAY.isoformat()}  \n**Track:** {project['track']}\n\n"
        f"{project['summary']}\n\n## What you'll learn\n\n{goals}\n\n"
        "## Run it\n\nRun python main.py from this folder.\n\n"
        "## Run the tests\n\nRun python -m unittest from this folder.\n\n"
        "Made with ♡ as part of the AliceAI daily project garden.\n"
    )
    (folder / "README.md").write_text(guide, encoding="utf-8")
    (folder / "main.py").write_text(project["code"], encoding="utf-8")
    (folder / "test_main.py").write_text(project["tests"], encoding="utf-8")
    index = ROOT / "projects" / "README.md"
    current = index.read_text(encoding="utf-8") if index.exists() else "# AliceAI Daily Projects 🌷\n\nA garden of small, runnable projects.\n\n"
    entry = f"- [{TODAY.isoformat()} · {project['title']}]({folder.name}/) — {project['summary']}\n"
    if entry not in current:
        index.write_text(current.rstrip() + "\n" + entry, encoding="utf-8")
    output = f"project_path=projects/{folder.name}\n"
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as handle:
            handle.write(output)
    print(output.strip())

if __name__ == "__main__":
    main()
