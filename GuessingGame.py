import random
def guessing_game():
    print("The number is 1-100")
    secret_number=random.randint(1,100)
while True:
    try:
     user=input("enter your number: ").strip
     guess=int(user)         
    except ValueError:
       print("enter a whole number: ")
       continue
    if guess>secret_number:
       print("Too High.Guess a lower number: ")
    elif guess<secret_number:
       print("Too Low.Guess a higher number: ")
    else:
       print(f"You guessed the number")
       break