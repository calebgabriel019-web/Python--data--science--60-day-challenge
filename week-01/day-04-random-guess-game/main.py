import random
def random_guess_game():
    a = int(input("Enter the number in the lower range you want to guess from: "))
    b = int(input("Enter the number in the upper range you want to guess from: "))
    secret = random.randint(a, b)

    try:
        while True:
            guess = int(input("Guess a number : "))
            if guess < a or guess > b:
                print("Error: enter the number in the range")
            else:
                if guess < secret:
                    print("This is lower than the number; Try again")
                elif guess > secret:
                    print("This is higher than the number; Try again")
                else:
                    print("This is the number ; Congratulations")
                    break
    except ValueError:
        print(" value error ,enter an appropriate value")

random_guess_game()