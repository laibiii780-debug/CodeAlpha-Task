import random

words = ["apple", "tiger", "house", "plant", "chair"]
secret_word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

display_word = ["_"] * len(secret_word)

print("Welcome to Hangman!")

while incorrect_guesses < max_incorrect and "_" in display_word:
    print("\nWord:", " ".join(display_word))
    print("Attempts left:", max_incorrect - incorrect_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct!")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess
    else:
        print("Wrong!")
        incorrect_guesses += 1

if "_" not in display_word:
    print("You won! Word:", secret_word)
else:
    print("You lost! Word was:", secret_word)
    
    