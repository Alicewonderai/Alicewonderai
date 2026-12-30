from collections import Counter
import re

def analyze_text(text: str) -> dict:
    words = re.findall(r"[a-zA-Z']+", text.lower())
    counts = Counter(words)
    return {"characters": len(text), "words": len(words),
            "unique_words": len(counts), "most_common": counts.most_common(3)}

if __name__ == "__main__":
    print(analyze_text(input("Plant some words: ")))
