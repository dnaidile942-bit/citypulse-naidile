# if true print else nothing  . it will not show error as well
marks = 70
if marks >= 35:
    print("PASS!")

# if and else
marks = 7
if marks - 2 in( 0,2,4,6):
    print("Even marks")
else:
    print("Odd marks")

# if else and elif elif and else
age = int(input("Enter age: "))
if age >= 40:
    print("old")
elif age >= 20:
    print("young")
elif age >= 12:
    print("adult")
else:
    print("child")    

# if else elif for +ve and -ve 
marks = int(input("Enter a marks: "))
if marks > 0:
    print("Positive")
elif marks < 0:
    print("Negative")
else:
    print("Zero")    

# comparing the numbers
a = int(input("Enter first num: "))
b = int(input("Enter second num: "))
if a > b:
    print(f"{a} is larger")
elif b > a:
    print(f"{b} is larger")
else:
    print("Both are equal")


# bool value for false 
is_pass = False
if is_pass:
    print("marks!")
else:
    print("another value")



