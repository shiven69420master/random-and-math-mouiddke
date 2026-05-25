import random

while True:
    user_action = input("Enter a choice (rock, paper, scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice (possible_actions)
    if user_action == computer_action:
        print("TIE TEI TEI")
    elif user_action == "rock":
        if computer_action == "paper":
            print("Computer wins :)))))))")
        else:
            print("You win :")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("You win!")
        else:
            print("Computer wins")
    elif user_action == "paper":
        if computer_action == "rock":
            print("You win!")
        else:
            print("Computer win!") 
    play_again=input("Wanna play again (y/n): ")
    if play_again != "y" or play_again != "Y":
        break                                                   