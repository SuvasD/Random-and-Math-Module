import random
playing=True
number=str(random.randint(0,9))
print(number)
print("Try to guess between 0,9 what my number is")
guess=input("Give me your best guess ")
if guess==number:
    print("You win")
    print("the number was", guess)
else:
    print("Not quite, try again")
