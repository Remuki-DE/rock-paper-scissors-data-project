import random
from logic import determine_winner
from data_logger import save_result

choices = ["rock","paper","scissors"]
user_history = []

def counter_move(move):
    if move == "rock":
        return "paper"
    elif move == "paper":
        return "scissors"
    else:
        return "rock"

while True:

    user = input("rock/paper/scissors or quit: ").lower()

    if user == "quit":
        break

    user_history.append(user)

    if len(user_history) > 2:
        most_common = max(set(user_history), key=user_history.count)
        computer = counter_move(most_common)
    else:
        computer = random.choice(choices)

    result = determine_winner(user, computer)

    print("Computer:", computer)
    print("Result:", result)

    save_result(user, computer, result)