import random
computer = random.choice(["rock","paper","scissors"])
user = (input("choose rock, paper or scissors:"))
print(" you chose", user) 
print("the computer chose", computer)
if computer == user:
    print("it is a tie")
elif (user == "rock" and computer == "scissors" ) or (user == "scissors" and computer == "paper") or (user== "paper" and computer == "rock"):
    print("you win")
else:
    print("you lose")