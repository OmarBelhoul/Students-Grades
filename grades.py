
students = {"Alex": 85, "Sara": 92, "Omar": 74, "Moni": 60}

name = input("Enter your name: ")

if name in students:
    grade=students[name]
    print("Your grade is:", grade)

    if grade>=60:
        print("You passed")
    else:
        print("You failed")
else:
    print("Name not found")