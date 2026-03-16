import pandas as pd

data = pd.read_csv("../data/game_results.csv")

print("Most common user move:")
print(data["user_move"].value_counts())

print("\nGame results:")
print(data["result"].value_counts())