def summarize_expenses(expenses: list[dict]) -> dict:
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
