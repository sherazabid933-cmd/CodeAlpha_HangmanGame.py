import random

# List of 5 predefined words
WORDS = ["python", "programming", "hangman", "computer", "keyboard"]

# Hangman stages (7 stages: 0 incorrect to 6 incorrect)
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


def display_state(word, guessed_letters, incorrect_guesses):
    """Display the current game state."""
    print(HANGMAN_STAGES[incorrect_guesses])

    # Display word with blanks
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word: " + display_word.strip())

    # Display incorrect guesses remaining
    print(f"Incorrect guesses left: {6 - incorrect_guesses}")
    print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
    print()


def get_player_guess(guessed_letters):
    """Get a valid letter guess from the player."""
    while True:
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1:
            print("Please enter exactly one letter.")
        elif not guess.isalpha():
            print("Please enter a valid letter (a-z).")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
        else:
            return guess


def play_hangman():
    """Main function to run the Hangman game."""
    print("=" * 40)
    print("       Welcome to Hangman!")
    print("=" * 40)

    # Pick a random word
    word = random.choice(WORDS)

    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6

    print(f"\nI've picked a word with {len(word)} letters. Let's play!\n")

    # Main game loop
    while True:
        display_state(word, guessed_letters, incorrect_guesses)

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print("🎉 Congratulations! You guessed the word:", word.upper())
            break

        # Check lose condition
        if incorrect_guesses >= max_incorrect:
            print("💀 Game Over! You've been hanged!")
            print("The word was:", word.upper())
            break

        # Get player's guess
        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess)

        if guess in word:
            print(f"✅ Good guess! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"❌ Wrong! '{guess}' is not in the word.\n")

    # Ask to play again
    print("\n" + "=" * 40)
    play_again = input("Play again? (yes/no): ").strip().lower()
    if play_again in ("yes", "y"):
        print()
        play_hangman()
    else:
        print("Thanks for playing! Goodbye! 👋")


# Entry point
if __name__ == "__main__":
    play_hangman()
