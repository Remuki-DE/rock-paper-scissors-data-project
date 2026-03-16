import csv

def save_result(user, computer, result):
    with open("../data/game_results.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([user, computer, result])