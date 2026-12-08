import random

WORDS = ["python", "computer", "internship", "programming", "developer"]
MAX_WRONG_GUESSES = 6


def display_word(word, guessed_letters):
    """Show guessed letters and hide the remaining letters."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def play_game():
    word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("\n=== HANGMAN GAME ===")
    print(f"Guess the word one letter at a time. You have {MAX_WRONG_GUESSES} incorrect guesses.")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print("\nWord:", display_word(word, guessed_letters))
        print(f"Incorrect guesses left: {MAX_WRONG_GUESSES - wrong_guesses}")
        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in word):
                print(f"\nCongratulations! You guessed the word: {word}")
                return
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    print(f"\nGame over! The word was: {word}")


if __name__ == "__main__":
    play_game()
