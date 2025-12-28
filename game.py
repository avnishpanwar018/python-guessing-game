import random

number=random.randint(1,100)
attempts=0

while True:
    try:
        guess=int(input("Guess the number between 1 and 100 : "))
        if 1<=guess<=100:
            attempts+=1
            if guess>number:
                print("Too high!")
            elif guess<number:
                print("Too low!")
            else:
                print(f"Yayy! You won in {attempts} attempts!")
                break
        else:
            print("Please enter a valid number!")
    except ValueError:
        print("Please enter a number!")