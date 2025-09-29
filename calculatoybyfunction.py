# hi jani      function sa call 
def add():
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    print(f"sum of {a} and {b} is : " , a+b)

def sub():
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    print(f"Difference of {a} and {b} is : " , a-b)

def mul():
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    print(f"Multiplication  of {a} and {b} is : " , a*b)

def div():
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    if b != 0:
      print(f"Division of {a} and {b} is : " , a/b)
    else:
        print("Generate errror bcz Its not not possible to divide by 0")
def pow():
    a=int(input("Enter number 1: "))
    b=int(input("Enter number 2: "))
    print(f"power of {a} into {b} is : " , a**b)
while True:
    print("Choose Operator +, -, *, /, ** and to exit write 'exit'")
    choice = input("Enter your choice: ")
    
    if choice == "exit":
        print("Bye! Thanks a lot")
        break
    elif choice == "+":
        add()
    elif choice == "-":
        sub()
    elif choice == "*":
        mul()
    elif choice == "/":
        div()
    elif choice == "**":
        pow()
    else:
        print("Choose correct operator please")
