import random
def rock_paper_scissors():
    choices = ["rock","paper","scissors"]
    while True:

        computer = random.choice(choices)
        player = input("Make your choice between rock,paper,scissors: ").lower()


        if player == "quit":
            print("Thank you for playing")
            break

        if player not in choices:
            print("Invalid choice.Please choose between rock,paper,scissors")
            continue

        print(f"Computer's choice: {computer}")

        
        if player == computer:
            print("It is a tie")
        elif player == "rock" and computer == "scissors" :
            print("You win")
        elif player == "paper" and computer == "rock":
            print("You win")
        elif player == "scissors" and computer =="paper":
            print("You win")
        else:
            print("You lose")

rock_paper_scissors()


