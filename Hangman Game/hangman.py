import random

# 1. Load words from the provided word list
try:
    with open("words.txt", "r") as file:
        words = [
            word.strip().lower()
            for word in file
            if word.strip().isalpha() and len(word.strip()) >= 4
        ]

except FileNotFoundError:
    print("Error: words.txt file not found!")
    print("Place words.txt in the same folder as hangman.py.")
    exit()

if not words:
    print("Error: No valid words found!")
    exit()


# 2. Select a random secret word
secret_word = random.choice(words)


# 3. Initialize game variables
correct_guesses = set()
guessed_letters = set()

wrong_guesses = 0
max_attempts = 6


# 4. ASCII Hangman stages
stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]


# 5. Welcome screen
print("\n================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the hidden word letter by letter.")
print("You have 6 incorrect attempts.")
print("Good luck!\n")


# 6. Main game loop
while wrong_guesses < max_attempts:

    # Display current Hangman stage
    print(stages[wrong_guesses])

    # Display masked word
    display_word = " ".join(
        letter.upper() if letter in correct_guesses else "_"
        for letter in secret_word
    )

    print("Word:", display_word)

    # Display previously guessed letters
    print("Guessed letters:", " ".join(sorted(guessed_letters)))

    # Display remaining attempts
    print("Remaining attempts:", max_attempts - wrong_guesses)

    # Check victory
    if all(letter in correct_guesses for letter in secret_word):
        print("\nCongratulations! You guessed the word!")
        break

    # Get player input
    guess = input("\nEnter a letter: ").strip().lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter only one alphabet letter.")
        continue

    # Prevent duplicate guesses
    if guess in guessed_letters:
        print("You already guessed that letter. Try again!")
        continue

    # Track guessed letter
    guessed_letters.add(guess)

    # Check the guess
    if guess in secret_word:
        correct_guesses.add(guess)
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")


# 7. Final result
if all(letter in correct_guesses for letter in secret_word):

    print("\n================================")
    print("          YOU WIN!")
    print("================================")
    print("You successfully guessed:", secret_word.upper())

else:

    print(stages[6])

    print("\n================================")
    print("          GAME OVER!")
    print("================================")
    print("The correct word was:", secret_word.upper())

print("\nThank you for playing Hangman!")
