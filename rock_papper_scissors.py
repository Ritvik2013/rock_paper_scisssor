import random

while True:

    choice=input("Enter rock paper or scissor")
    computer_action=["rock","paper","scissor"]

    outcome=random.choice(computer_action)
    print(f"\nYou chose {choice} and the computer chose {outcome}\n")

    if outcome==choice:
        print("Tie")
    elif choice=="scissor":
        if outcome=="paper":
            print("You won")
        elif outcome=="rock":
            print("You lost")
    elif choice=="paper":
        if outcome=="rock":
            print("You won")
        elif outcome=="scissor":
            print("You lost")
    elif choice=="rock":
        if outcome=="scissor":
            print("You won")
        elif outcome=="paper":
            print("You lost")
    
    question=input("Do you want to play agian: ")
    if question=="yes":
        continue
    elif question=="no":
        break