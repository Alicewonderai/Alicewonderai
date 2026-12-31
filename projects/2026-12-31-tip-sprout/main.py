def calculate_split(bill: float, tip_percent: float, people: int) -> float:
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
