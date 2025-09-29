# generating a student Grade .........
while True:
    stu1=str(input("Enter the name of student: "))
    english=int(input("Enter Marks Of English: "))
    maths=int(input("Enter Marks Of Maths: "))
    urdu=int(input("Enter Marks Of Urdu: "))

    score = (english+urdu+maths)/3
    totalMarks= english+maths+urdu
    print(totalMarks)
    
    if score > 90 and score<=100 :
        print(f"{stu1} got A+1 And Did well")
    elif score > 80 and score<=90 :
        print(f"{stu1} got A1 And Did well")
    elif score > 70 and score<=80 :
        print(f"{stu1} got A+ And Did well")
    elif score > 60 and score<=70 :
        print(f"{stu1} got A And Did well")
    else :
        print(f"{stu1} are fail according to ssuet")
    
    choice =input("Enter you choice want to continue press small y and for stop press small n: (y/n)")
    if choice.lower()!= "y":
        print("Bye sir I am happy to help you")
        break
      

    