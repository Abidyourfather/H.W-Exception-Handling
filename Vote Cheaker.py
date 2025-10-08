try:
    age = int(input("Enter your age:  "))
    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")
except ValueError:
    print("Please enter a number. Not text")
except ZeroDivisionError:
    print("Division by zero cant be possible.")
except: 
    print("Some error happen")