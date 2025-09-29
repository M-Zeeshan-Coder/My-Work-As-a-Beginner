while True:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    operator = input("Choose operator (+ - * /): ")

    if operator == "+":
        print(f"{num1} + {num2} = {num1 + num2}")
    elif operator == "-":
        print(f"{num1} - {num2} = {num1 - num2}")
    elif operator == "*":
        print(f"{num1} * {num2} = {num1 * num2}")
    elif operator == "/":
        if num2 != 0:
            print(f"{num1} / {num2} = {num1 / num2}")
        else:
            print("Error: cannot divide by zero")
    else:
        print("Invalid operator!")

    # ask user if they want to continue
    choice = input("Do you want to calculate again? (y/n): ")
    if choice.lower() != "y":
        print("Exiting calculator... Bye!")
        break
