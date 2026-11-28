import random

words = {
    "Fruits": ["apple", "mango", "orange", "banana"],
    "Animals": ["tiger", "elephant", "rabbit", "monkey"],
    "Technology": ["python", "computer", "internet", "keyboard"]
}

max_attempts = 6

print("================================")
print("       HANGMAN GAME")
print("================================")

while True:
    category = random.choice(list(words.keys()))
    secret_word = random.choice(words[category])

    guessed_letters = []
    incorrect_letters = []
    attempts = 0

    print("\nCategory:", category)
    print("Guess the hidden word!")
    print("You have 6 incorrect attempts.")

    while attempts < max_attempts:
        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Correct letters:", guessed_letters)
        print("Wrong letters:", incorrect_letters)
        print("Remaining attempts:", max_attempts - attempts)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            break

        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one letter.")
            continue

        if guess in guessed_letters or guess in incorrect_letters:
            print("You already guessed that letter!")
            continue

        if guess in secret_word:
            guessed_letters.append(guess)
            print("Correct guess!")
        else:
            incorrect_letters.append(guess)
            attempts += 1
            print("Wrong guess!")

    else:
        print("\nGame Over!")
        print("The correct word was:", secret_word)

    play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if play_again != "yes":
        print("\nThank you for playing!")
        break
