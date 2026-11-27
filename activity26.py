from activity25 import numbers
from activity25 import sum
from activity25 import box
from activity25 import my_Factorial
import os

while True:
    print("MINI MENU")
    print("select the number of the activity you want to do")
    print("1- Numbers")
    print("2- Sum")
    print("3- Box")
    print("4- Factorial")
    print("5- Exit")
    choose= int(input("What is your choice? -->  "))

    if choose == 1:
        os.system('cls')
        print("numbers")
        size = int(input("What is the size of the numbers? -->  "))
        numbers(size)
        continue
    elif choose == 2:
        os.system('cls')
        print("simple sum")
        num1 = int(input("What is the first number? -->  "))
        num2 = int(input("What is the second number? -->  "))
        print("The sum is", sum(num1, num2))
        continue
    elif choose == 3:
        os.system('cls')    
        print("box")
        size = int(input("What is the size of the box? -->  "))
        box(size)
        continue
    elif choose == 4:
        os.system('cls')
        print("factorial")
        number = int(input("What is the number? -->  "))
        print("The factorial of", number, "is", my_Factorial(number))
        continue
    elif choose == 5:
        os.system('cls')
        print("SYSTEM EXIT")
        break
    else:
        print("INVALID CHOICE")
        continue