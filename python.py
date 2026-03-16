import pandas as pd

data = pd.read_csv("training_data.csv")

print("Training Data:\n", data)


concepts = data.iloc[:, :-1].values
target = data.iloc[:, -1].values

h = concepts[0].copy()

print("\nInitial Hypothesis:", h)

for i in range(len(target)):
    if target[i] == "Yes":
        for j in range(len(h)):
            if h[j] != concepts[i][j]:
                h[j] = '?'

print("\nFinal Hypothesis:", h)