import random 
number = random.randint(1,60)
print("welcome to the number guessing game, you need to guess a random number between 1-60")

while True:
    guess= int(input("enter your guess"))
    if guess == number :
        print("you got it!")
        break 

    else:
        print("that was the wrong number, please try again")
        if guess < number:
            print("your number is to low")
        else:
            print("your number is to high ")