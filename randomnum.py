import random

num = random.randint(1, 100)

while True:
    n1 = int(input("Enter the number between 1 and 100: "))

    if n1 == num:
        print("You won!")
        break

    elif n1 < num and n1 > 0:
        print("Too low!")
    elif n1 > num and n1 < 100:
        print("Too high!")

    else:
        print("Invalid")