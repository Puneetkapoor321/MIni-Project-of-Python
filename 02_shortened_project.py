''' 
1 - Snake
-1 - Water
0 - Gun
'''

import random

computer = random.choice([-1, 1, 0])
youUser = input("Enter your choice:")

# By now we have 2 user (variables) you and computer

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

you = youDict[youUser]

print(
    f"You choose:{reverseDict[you]}\nComputer choose:{reverseDict[computer]}")

# This is the some short logic for play this game code

if ((computer - you) == -1 or (computer - you) == 2):
    print("You Lose!")
else: 
    print("You Win!")

'''
if (computer == you):
    print("It's Draw!")
else:
    if (computer == 1 and you == -1):
        print("You Win!")
    elif (computer == -1 and you == 1):
        print("You Win!")
    elif (computer == 0 and you == 1):
        print("You Lose!")
    elif (computer == -1 and you == 0):
        print("You Lose!")
    elif (computer == 1 and you == 0):
        print("You Win!")
    elif (computer == 0 and you == -1):
        print("You Win!")
    else:
        print("Sorry, Something went wrong!")
'''
