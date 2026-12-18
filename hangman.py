import random

WORDS = ["python", "coding", "intern", "script", "github"]
MAX_INCORRECT_GUESSES = 6


def format_word_progress(secret_word: str, guessed_letters: list[str]) -> str:
    """Return the secret word with unguessed letters masked as underscores."""
    display_chars = []
    for letter in secret_word:
        if letter in guessed_letters:
            display_chars.append(letter)
        else:
            display_chars.append("_")
    return " ".join(display_chars)


def is_word_guessed(secret_word: str, guessed_letters: list[str]) -> bool:
    """Return True if every letter in secret_word has been guessed."""
    for letter in secret_word:
        if letter not in guessed_letters:
            return False
    return True


def play_hangman(words: list[str] = WORDS, max_incorrect: int = MAX_INCORRECT_GUESSES) -> bool:
    """Run one round of text-based Hangman and return True if the player wins."""
    secret_word = random.choice(words).lower()
    guessed_letters: list[str] = []
    incorrect_guesses = 0

    print("=== Welcome to Hangman ===")
    print(f"Guess the word one letter at a time. You have {max_incorrect} incorrect guesses allowed.\n")

    while incorrect_guesses < max_incorrect:
        progress = format_word_progress(secret_word, guessed_letters)
        remaining = max_incorrect - incorrect_guesses

        print(f"Word: {progress}")
        print(f"Incorrect guesses left: {remaining}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(guessed_letters)}")

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single alphabetic letter.\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.\n")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.\n")
            if is_word_guessed(secret_word, guessed_letters):
                print(f"Congratulations! You guessed the word '{secret_word}'!")
                return True
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    print(f"Game over! You ran out of guesses. The word was '{secret_word}'.")
    return False


def main() -> None:
    """Entry point for the Hangman console game."""
    try:
        while True:
            play_hangman()
            again = input("\nDo you want to play again? (y/n): ").strip().lower()
            if again != "y":
                print("Thanks for playing Hangman!")
                break
            print()
    except (EOFError, KeyboardInterrupt):
        print("\nGame exited.")


if __name__ == "__main__":
    main()
