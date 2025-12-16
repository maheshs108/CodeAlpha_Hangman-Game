# hangman_game.py
# Simple text-based Hangman game

import random

WORDS = ["python", "program", "hangman", "developer", "code"]
MAX_WRONG_GUESSES = 6


def get_masked_word(secret_word, guessed_letters):
    """Return the word display with _ for not-yet-guessed letters."""
    return " ".join([letter if letter in guessed_letters else "_" for letter in secret_word])


def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("🎮 Welcome to Hangman!")
    print(f"You have {MAX_WRONG_GUESSES} wrong guesses allowed.")
    print("Guess the word:")

    while True:
        print("\nWord:", get_masked_word(secret_word, guessed_letters))
        print("Guessed letters:", " ".join(sorted(guessed_letters)) if guessed_letters else "None")
        print(f"Wrong guesses: {wrong_guesses}/{MAX_WRONG_GUESSES}")

        guess = input("Enter a letter: ").strip().lower()

        # Basic input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("✅ Good guess!")

            # Check win condition
            if all(letter in guessed_letters for letter in secret_word):
                print("\n🎉 Congratulations! You guessed the word:", secret_word)
                break
        else:
            wrong_guesses += 1
            print("❌ Wrong guess!")

            if wrong_guesses >= MAX_WRONG_GUESSES:
                print("\n💀 Game Over! You've used all your guesses.")
                print("The word was:", secret_word)
                break


def main():
    while True:
        play_hangman()
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing Hangman! Goodbye 👋")
            break


if __name__ == "__main__":
    main()
