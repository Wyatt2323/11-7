# PSEUDOCODE:
# -------------------------
# 1. Prompt the user to enter a line of text.
# 2. Normalize the text (lowercase).
# 3. Split text into words (basic whitespace split).
# 4. Count total words and occurrences of each distinct word.
# 5. Print total word count and top few word frequencies.
# -------------------------

from collections import Counter

def main():
    text = input("Enter a sentence or paragraph:\n").strip()
    if not text:
        print("No text provided.")
        return

    # Basic normalization and splitting
    words = text.lower().split()
    total = len(words)
    counts = Counter(words)

    print(f"\nTotal words: {total}")
    print("Word frequencies:")
    for word, count in counts.most_common():
        print(f"  {word}: {count}")

if __name__ == "__main__":
    main()