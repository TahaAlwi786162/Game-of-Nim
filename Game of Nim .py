# Taha Alwi
# Friday Nov, 14
# ICS3U0-1
# This app is a  game of Nim starts with a random number of stones between 15 and 30.  Two players alternate turns and on each turn may take either 1, 2, or 3 stones from the pile.  The player forced to take the last stone loses.

import random  # use random library for computer pick

# player move

def player_move(stones):
    while True:   # keep asking until the number is valid
        try:
            move = int(input("Its your turn so take 1, 2, or 3 stones: "))   # get number and stores it in a variable from the player
           
            if move >= 1 and move <= 3 and move <= stones:   # check if the numbers are  1,2,3 and are not more than the stones
                break  # stop and breaks from the while loop
            print("Your input is invalid so pick 1,2,3 and not more than stones left") # If the number is not 1,2,3 it'll show you a error
       
        except:  # if its not a number
            print("Invalid input. Enter a number from 1,2,3: ")  # tell the user not to enter a letter, only a number listed (1,2,3)
   
    return move  

# normal computer move
def computer_move_random(stones):
    move = random.randint(1, min(3, stones))   # this line picks a random number from 1, 2, or 3 or less if fewer stones left
    print(f"Computer takes "+str(move)+" stones.")  # show number to the user screen
    return move  

# smart computer move
def computer_move_smart(stones):
    target = (stones - 1) % 4  # This part of the code tries to leave these numbers to win (1,5,9,13,17,21)
    if target == 0:  # If the target has a number between 1,5,9,13,17,21 then it chouses a random number
        move = random.randint(1, min(3, stones))  # This part picks a random number
    else:
        move = target  # pick smart number

    print(f"Smart Computer takes "+ str(move)+" stones.")  # Outputs the number to the user
    return move  

# =========================
# GAME FUNCTION (NEW WRAPPER)
# =========================

def start_game():

    # main game
    print("Welcome to Nim!")  # In the beginning of the program it introduces the game of Nim
    print("In the game of Nim the player take turns removing 1, 2, or 3 stones from a pile. The player or computer who takes the last stone loses.") # This line explains the game
    stones = 21  # start with 21 stones
    print("There are 21 stones so take 1,2, or 3 each turn\n")  # explains the rules

    while True:  # This wile true loop keep asking the user to pick the easy mode or hard mode with exception handling
        try:
            print("Choose computer difficulty:\n")
            print("Normal Computer = 1")  
            print("Smart Computer = 2")
            choice = int(input("Enter 1 or 2: "))  # get input as number
            if choice == 1:
                comp_type = "random"  # normal computer
                break  
            elif choice == 2:
                comp_type = "smart"  # smart computer
                break  
            else:
                print("Invalid choice. Type 1 or 2")  # if the number is not 1 or 2
        except:  # input not a number
            print("Invalid input. Type 1 or 2")  # if the input was anything besides a number
           
    player_turn = True  # player start



    # This part of the code handles the interaction between user and backend make sure sure that the turns are rotating properly
    while stones > 0:  # play until no stones
        print(f"\nStones left: "+str(stones))  # show stones left

        if player_turn:  # player turn
            move = player_move(stones)  # call player move
        else:  # computer turn
            if comp_type == "smart":  # smart or random
                move = computer_move_smart(stones)  # smart move
            else:
                move = computer_move_random(stones)  # random move

        stones -= move  # this remove stones
        player_turn = not player_turn  # this line switches turn

    # This part of the code checks the winner of the game
    if player_turn:  
        print("\nComputer took last stone. YOU WIN!")  # player win
    else:
        print("\nYou took last stone. Computer wins!")  # computer win

    input("\nPress Enter to return to homepage...")


# =========================
# HOMEPAGE LOOP
# =========================

while True:
    print("\n====================")
    print("      NIM GAME      ")
    print("====================")
    print("1. Play Game")
    print("2. Exit")

    try:
        option = int(input("Choose an option: "))

        if option == 1:
            start_game()
        elif option == 2:
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1 or 2.")

    except:
        print("Invalid input. Enter 1 or 2.")
