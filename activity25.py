def numbers(size):
    for x in range (size):
        for y in range (size, 0, -1):
            print("*", end=" ")
        print()

def sum(x, y):
    return x+y

def box(size):
    for x in range(size + 1):
        for y in range (size + 1):
            if x == 0 or y == 0 or x == size or y == size:
                print("*", end=" ")
            else :
                print(" ", end=" ")
        print()

def my_Factorial(number):
    fact = 1
    for x in range (number, 0, -1):
        fact *= x
    return fact

numbers(16)
numbers(23)
numbers(6)

print(sum(30, 3))
print(sum(3, 23))
print(sum(30, 13))

box(3)
box(3)

print(my_Factorial(5))