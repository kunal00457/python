import random

def start_game():

    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Guess a number (1, 100): "))
        attempts += 1
        if guess < number:
            print("Too Low! Try Again")
        elif guess > number:
            print("Too High! Try Again")
        else: 
            print(f"Correct! You guessed it in {attempts} attempts.")
            break

    # If the user wants to play the game

    play_again = input(" Want to play again? (yes/no): ").lower().strip()
    if play_again == "yes":
        start_game()
    else:
        print(" Thanks for playing Guess The Word. ")
        
# Begin the game
start_game()