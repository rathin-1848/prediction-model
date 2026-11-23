"""Train and export the original hand-written gradient descent model.

The dataset, train/test split, initial values and update rule are taken
from the supplied train.py. Run this script only if you want to retrain.
"""

import json
from pathlib import Path

# Dataset from original script: [study hours, attendance %, previous marks]
students = [
    [1, 50, 30],
    [2, 55, 35],
    [3, 60, 40],
    [4, 65, 45],
    [5, 70, 50],
    [6, 75, 55],
    [7, 80, 60],
    [8, 85, 65],
    [9, 90, 70],
    [10, 95, 75],
]
final_marks = [35, 40, 45, 50, 55, 60, 65, 70, 75, 80]

train_x = students[:8]
train_y = final_marks[:8]

weights = [0.0, 0.0, 0.0]
bias = 0.0
learning_rate = 0.00001
epochs = 10000
n = len(train_x)

# Exactly the same gradient descent calculation as the uploaded script.
for epoch in range(epochs):
    dw = [0.0, 0.0, 0.0]
    db = 0.0

    for i in range(n):
        prediction = bias
        for j in range(3):
            prediction += weights[j] * train_x[i][j]

        error = prediction - train_y[i]
        for j in range(3):
            dw[j] += error * train_x[i][j]
        db += error

    for j in range(3):
        dw[j] = (2 / n) * dw[j]
        weights[j] -= learning_rate * dw[j]

    db = (2 / n) * db
    bias -= learning_rate * db

output = {
    "model_type": "handwritten_linear_regression_gradient_descent",
    "feature_names": ["Study Hours", "Attendance (%)", "Previous Marks"],
    "weights": weights,
    "bias": bias,
    "training_samples": len(train_x),
    "total_examples": len(students),
    "learning_rate": learning_rate,
    "epochs": epochs,
}

model_path = Path(__file__).resolve().parent / "model.json"
with model_path.open("w", encoding="utf-8") as file:
    json.dump(output, file, indent=2)

print(f"Model saved to {model_path}")
print("Weights:", weights)
print("Bias:", bias)
print("Note: Dataset contains only 10 hand-written example rows; this is a demo, not a validated predictor.")
