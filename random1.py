import random
number = random.randint(0,10)
while True:
    guess = int(input("guess the number between zero and ten"))
    if number == guess:
        print("you win the game")
        break
    else:
        print("try again")