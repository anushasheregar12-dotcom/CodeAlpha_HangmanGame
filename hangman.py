import random

# List of predefined words
words = ["apple", "python", "computer", "school", "coding"]

# Randomly select one word
word = random.choice(words)

# Store the letters guessed by the player
guessed_letters = []

# Count the number of wrong guesses
wrong_guesses = 0

# Maximum number of wrong guesses allowed
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")

# Continue the game until the player wins or reaches 6 wrong guesses
while wrong_guesses < max_wrong_guesses:

    display_word = ""

    # Display guessed letters and hide the remaining letters
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses:", wrong_guesses, "/", max_wrong_guesses)

    # Check if the player has guessed the complete word
    if "_" not in display_word:
        print("Congratulations! You guessed the word!")
        break

    # Get a letter from the player
    guess = input("Enter a letter: ").lower()

    # Check whether the input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check whether the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # Add the guessed letter to the list
    guessed_letters.append(guess)

    # Check whether the guessed letter is in the word
    if guess in word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# This runs when the player uses all 6 wrong guesses
else:
    print("\nGame Over!")
    print("The word was:", word)