import random

# Step 1: Create a list of 5 predefined words
words = ["apple", "house", "train", "river", "pizza"]

# Step 2: Choose a random word
secret_word = random.choice(words)

# Step 3: Create a list of underscores
display_word = ["_"] * len(secret_word)

# Step 4: Store guessed letters
guessed_letters = []

# Step 5: Set maximum incorrect guesses
incorrect_guesses = 0
max_guesses = 6

print("Welcome to Hangman!")

# Step 6: Game loop
while incorrect_guesses < max_guesses and "_" in display_word:

    print("\nWord:", " ".join(display_word))
    print("Incorrect guesses left:", max_guesses - incorrect_guesses)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if letter is in the word
    if guess in secret_word:
        print("Correct!")

        # Reveal matching letters
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                display_word[i] = guess

    else:
        print("Wrong guess!")
        incorrect_guesses += 1

# Step 7: End of game
if "_" not in display_word:
    print("\nCongratulations! You guessed the word:", secret_word)
else:
    print("\nGame Over!")
    print("The word was:", secret_word)