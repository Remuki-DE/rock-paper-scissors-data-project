def determine_winner(user, computer):

    if user == computer:
        return "Tie"

    elif user == "rock" and computer == "scissors":
        return "User Win"

    elif user == "paper" and computer == "rock":
        return "User Win"

    elif user == "scissors" and computer == "paper":
        return "User Win"

    else:
        return "Computer Win"