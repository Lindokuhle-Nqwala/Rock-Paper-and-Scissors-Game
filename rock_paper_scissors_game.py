# Import of the random module
import random

# Set constants (DRY principle)
ROCK = "r"
PAPER = "p"
SCISSORS = "s"

# A tuple for choices
emojis = { "r": "🪨", "p": "📃", "s": "✂️"}
choices = tuple(emojis.keys())

# Declare user choice function to get user choice
def get_user_choice():
 while True:
    user_choice = input("Play the game choose one option(r/p/s): ").lower()
    if user_choice in choices:
        return user_choice
    else:
        print("Invalid choice, try again!")


# Function to display choices
def display_choices(user_choice, computer_choice):
    print(f"You chose, {emojis[user_choice]}")
    print(f"Computer chose, {emojis[computer_choice]}")


# Function to determine the winner
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("It's a tie")

    elif (
        (user_choice == ROCK and computer_choice == SCISSORS) or
        (user_choice == SCISSORS and computer_choice == PAPER) or
        (user_choice == PAPER and computer_choice == ROCK)):
        print("You Win!")
    else:
        print("You Lose.")


def play_game():
    while True:

        user_choice = get_user_choice()

        computer_choice = random.choice(choices)

        display_choices(user_choice, computer_choice)
        determine_winner(user_choice, computer_choice)

        game_to_continue = input("Do you want to continue (y/n): ").lower
        if game_to_continue == "n":
            break

play_game()
