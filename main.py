"""Play a number guessing game or count the words in a UTF-8 text file."""

import random
import string
from collections import Counter
from pathlib import Path


MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7
STARTING_POINTS = 100
WRONG_GUESS_COST = 10
TOP_WORDS = 10
SAMPLE_FILE = Path(__file__).resolve().with_name("sample.txt")
PUNCTUATION = string.punctuation + "…“”‘’–—"
PUNCTUATION_TO_SPACE = str.maketrans({mark: " " for mark in PUNCTUATION})


def read_guess(attempt):
    """Wait for a whole number in range without spending an attempt."""
    while True:
        value = input(f"Guess {attempt}/{MAX_ATTEMPTS} ({MIN_NUMBER}-{MAX_NUMBER}): ").strip()
        try:
            guess = int(value)
        except ValueError:
            print("Enter a whole number, such as 42.")
            continue

        if MIN_NUMBER <= guess <= MAX_NUMBER:
            return guess
        print(f"Choose a number from {MIN_NUMBER} to {MAX_NUMBER}.")


def play_round(best_score):
    """Run one round and return the updated best score for this session."""
    secret = random.randint(MIN_NUMBER, MAX_NUMBER)
    print(f"\nI picked a number from {MIN_NUMBER} to {MAX_NUMBER}.")
    print(f"You have {MAX_ATTEMPTS} valid guesses.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = read_guess(attempt)
        if guess == secret:
            wrong_guesses = attempt - 1
            score = STARTING_POINTS - WRONG_GUESS_COST * wrong_guesses
            print("Correct!")
            break
        print("Too low." if guess < secret else "Too high.")
    else:
        score = 0
        print(f"Out of guesses. The number was {secret}.")

    best_score = max(best_score, score)
    print(f"Attempts used: {attempt}/{MAX_ATTEMPTS}")
    print(f"Round score: {score}")
    print(f"Session best: {best_score}")
    return best_score


def play_again():
    """Read a yes or no answer, accepting the short forms too."""
    while True:
        response = input("Play another round? (y/n): ").strip().lower()
        if response in {"y", "yes"}:
            return True
        if response in {"n", "no"}:
            return False
        print("Please enter y or n.")


def count_words(path):
    """Read a text file, normalise case and count its whitespace-delimited words."""
    with path.open(encoding="utf-8") as source:
        text = source.read().lower()

    # Spaces keep neighbouring words separate in text such as "red,blue".
    words = text.translate(PUNCTUATION_TO_SPACE).split()
    return Counter(words)


def show_word_count():
    """Read a chosen file and display its totals and most common words."""
    entry = input("Text file path (Enter for sample.txt): ").strip().strip('"')
    path = Path(entry) if entry else SAMPLE_FILE

    try:
        counts = count_words(path)
    except FileNotFoundError:
        print("File not found. Check the path or press Enter to use sample.txt.")
        return
    except UnicodeDecodeError:
        print("This file could not be read as UTF-8. Save it as a UTF-8 text file and try again.")
        return
    except (OSError, ValueError):
        print("Could not open the file. Choose a readable text file and try again.")
        return

    print(f"\nFile: {path.name}")
    print(f"Total words: {sum(counts.values())}")
    print(f"Unique words: {len(counts)}")
    if not counts:
        print("The file contains no words.")
        return

    top_words = counts.most_common(TOP_WORDS)
    width = max(12, max(len(word) for word, _ in top_words))
    print(f"\nTop {len(top_words)} words")
    print(f"{'Word':<{width}} {'Count':>5}")
    print(f"{'-' * width} {'-' * 5}")
    for word, frequency in top_words:
        print(f"{word:<{width}} {frequency:>5}")


def main():
    best_score = 0
    while True:
        print("\nNumber Guessing Game & Word Counter")
        print("1. Play the game")
        print("2. Count words in a file")
        print("3. Quit")
        choice = input("Choose 1, 2, or 3: ").strip()

        if choice == "1":
            while True:
                best_score = play_round(best_score)
                if not play_again():
                    break
        elif choice == "2":
            show_word_count()
        elif choice == "3":
            print("Goodbye!")
            return
        else:
            print("Choose 1, 2, or 3 from the menu.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
