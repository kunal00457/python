import random

# Computer Guess The Word - A Scrambled word Guessing Game.
# List of words
def start_game():
    words = [
        "python", "programming", "developer", "function", "variable",
        "algorithm", "syntax", "compile", "debug", "iteration",
        "recursion", "string", "integer", "boolean", "dictionary",
        "tuple", "list", "array", "object", "class"
        ]

    # Select a Random word
    original_word = random.choice(words)
    scrambled_word = "".join(random.sample(original_word, len(original_word)))

    print("Welcome To 'Guess The Word'!")
    print(f"Scrambled Word: {scrambled_word}")

    # Give the user 3 attempts to guess the word
    attempts = 3
    while attempts > 0:
        guess = input("Your guess: ").lower()

        if guess == original_word:
            print("Congratulations! You guessed it right.")
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Wrong Guess! Try Again. Attempts left: {attempts}")
            else:
                print(f"Out of Attempts! The correct word was '{original_word}'.")

    # If the user wants to play the game

    play_again = input(" Want to play again? (yes/no): ").lower().strip()
    if play_again == "yes":
        start_game()
    else:
        print(" Thanks for playing Guess The Word. ")
    
# Begin the game
start_game()