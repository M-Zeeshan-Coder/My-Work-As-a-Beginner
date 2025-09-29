import random
guess = random.randint(1,100)
attempts = 0
while True:
    print("Guess the  number Between 1 to 100 which I already in my momory: ")
    num = int(input("Enter the number: "))
    attempts = attempts + 1
    if num == guess:
        print("Congralution you did it and in ", attempts, "attempts")
        break
    elif num > guess:
        print("Too High, choose lower number")
    elif num < guess:
        print("Too low, choose higher number")
    