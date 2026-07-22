import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_squared_error, r2_score

# Load Dataset
import os
import pandas as pd

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "50_Startups.csv")

dataset = pd.read_csv(csv_path)

X = dataset.iloc[:, :-1]
y = dataset.iloc[:, -1].values

# One Hot Encoding
ct = ColumnTransformer(
    [('encoder', OneHotEncoder(drop='first'), ['State'])],
    remainder='passthrough'
)

X = ct.fit_transform(X)

# Convert to array
X = np.array(X, dtype=float)

# Feature Scaling
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Initialize Parameters
m = X_train.shape[0]
n = X_train.shape[1]

weights = np.zeros(n)
bias = 0

learning_rate = 0.01
epochs = 2000

# Gradient Descent
for epoch in range(epochs):

    y_pred = np.dot(X_train, weights) + bias

    dw = (1/m) * np.dot(X_train.T, (y_pred - y_train))
    db = (1/m) * np.sum(y_pred - y_train)

    weights -= learning_rate * dw
    bias -= learning_rate * db

# Testing
predictions = np.dot(X_test, weights) + bias

print("Bias (Intercept):")
print(bias)

print("\nWeights:")
print(weights)

print("\nMSE:")
print(mean_squared_error(y_test, predictions))

print("\nR2 Score:")
print(r2_score(y_test, predictions))