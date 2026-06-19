import random

# List of words
words = [
    "apple", "banana", "orange", "coconut",
    "pineapple", "mango", "peach"
]

# Select a random word
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

# Display word
display_word = ["_"] * len(word)

print("=== Welcome to Hangman Game ===")

while wrong_guesses < max_wrong_guesses and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    print("Wrong guesses left:", max_wrong_guesses - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# Game result
if "_" not in display_word:
    print("\n🎉 Congratulations! You won!")
    print("The word was:", word)
else:
    print("\n💀 Game Over!")
    print("The word was:", word)