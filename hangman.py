import random

# List of predefined words
words = ["python", "computer", "programming", "developer", "keyboard"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_wrong_guesses = 6
wrong_guesses = 0

print("=" * 40)
print("       WELCOME TO HANGMAN GAME")
print("=" * 40)

print("\nGuess the hidden word one letter at a time.")
print("You can make a maximum of 6 incorrect guesses.\n")

# Main game loop
while wrong_guesses < max_wrong_guesses:

    # Display the word with guessed letters
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed letters:", ", ".join(guessed_letters))
    print("Incorrect guesses:", wrong_guesses, "/", max_wrong_guesses)

    # Check if the player has guessed the complete word
    if all(letter in guessed_letters for letter in word):
        print("\nCongratulations!")
        print("You guessed the word:", word)
        break

    # Get user's guess
    guess = input("\nEnter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # Add guess to the list
    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# If player reaches maximum incorrect guesses
if wrong_guesses == max_wrong_guesses:
    print("\nGame Over!")
    print("The word was:", word)

print("\nThank you for playing!")