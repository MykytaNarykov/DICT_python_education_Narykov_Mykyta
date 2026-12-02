
import random
from pathlib import Path

name = input("Enter your name: ")
print(f"Hello, {name}")

rating = 0

rating_file = Path(__file__).with_name("rating.txt")

if rating_file.exists():
    with open(rating_file, "r", encoding="utf-8") as file:
        for line in file:
            player, score = line.split()

            if player == name:
                rating = int(score)
                break

user_options = input()

if user_options == "":
    options = ["rock", "paper", "scissors"]
else:
    options = user_options.split(",")

print("Okay, let's start")

while True:
    user_choice = input()

    if user_choice == "!exit":
        print("Bye!")
        break

    if user_choice == "!rating":
        print(f"Your rating: {rating}")
        continue

    if user_choice not in options:
        print("Invalid input")
        continue

    computer_choice = random.choice(options)

    index = options.index(user_choice)

    other_options = options[index + 1:] + options[:index]

    half = len(other_options) // 2

    losing_options = other_options[:half]

    if user_choice == computer_choice:
        print(f"There is a draw ({computer_choice})")
        rating += 50

    elif computer_choice in losing_options:
        print(f"Sorry, but the computer chose {computer_choice}")

    else:
        print(f"Well done. The computer chose {computer_choice} and failed")
        rating += 100



