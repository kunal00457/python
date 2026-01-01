# ROCK - PAPER - SCISSOR Program using Random Module
# Import Random Module

import random

# Function ton play game

def start_game():
    
    # Print games rules and instructions
    
    print(" This is Javapoint's Rock-Paper-Scissor! ")
    print(" Please Enter your choice: ")
    print(" Choice 1: Rock ")
    print(" Choice 2: Paper ")
    print(" Choice 3: Scissor ")

    # To take the user input

    choice_user = int(input(" Select any ooptions from (1-3): "))

    # Radiant() Function which generates random number by computer

    choice_machine = random.randint(1,3)

    # Display the machines choice

    print(" Options choosed by Machine is: ", end = " ")
    if choice_machine == 1:
        print(" Paper ")
    else:
        print(" Scissors ")

    # To declare who the winner is
    if choice_user == choice_machine:
        print(" Wow It's a tie! ")
    elif choice_user == 1 and choice_machine == 3:
        print(" Congratualations!! You won! ")
    elif choice_user == 2 and choice_machine == 1:
        print(" Congratulations!! You won! ")
    elif choice_user and 3 and choice_machine == 2:
        print(" Congratulations!! You won! ")
    else:
        print(" Sorry! The Machine won the Game? ")
    
    # If the user wants to play the game

    play_again = input(" Wabt to play again? (yes/no): ").lower().strip()
    if play_again == "yes":
        start_game()
    else:
        print(" Thanks for playing Rock-Paper-Scissor ")
    
# Begin the game
start_game()