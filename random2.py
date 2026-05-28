import random

while True:
    user_action = input("Enter a choice (rock, paper, scissors): ")

    possible_actions = ["rock", "paper", "scissors"]

    computer_action = random.choice (possible_actions)

    if computer_action == user_action:
        print("it is a tie")
    elif user_action == "rock":
        if computer_action == "paper":
            print("computer win")
        else:
            print("you win")

    elif user_action == "paper":
        if computer_action == "scissors":
            print("computer win")
        else:
            print("you win")

    elif user_action == "scissors":
        if computer_action == "rock":
            print("computer win")
        else:
            print("you win")