import random as r
computer=r.randint(1,10)
user=int(input("guess the number: "))
while True:
    if user>computer:
        print("too high")
    elif user<computer:
        print("too low")
    else:
        print("you found it")
    break

     