def recommend(preferences: set[str], items: dict[str, set[str]]) -> list[tuple[str, int]]:
    ranked = [(name, len(preferences & tags)) for name, tags in items.items()]
    return sorted(ranked, key=lambda pair: (-pair[1], pair[0]))
if __name__ == "__main__":
    interests = {"fantasy", "mystery"}
    books = {"Moonlit Library": {"fantasy", "magic"},
             "The Quiet Clue": {"mystery", "crime"},
             "Garden Notes": {"nature", "poetry"}}
    print(recommend(interests, books))
