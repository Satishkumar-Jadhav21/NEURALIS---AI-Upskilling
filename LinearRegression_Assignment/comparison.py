import os
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# -------------------------------------------------------
# Load Dataset
# -------------------------------------------------------

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "50_Startups.csv")

dataset = pd.read_csv(csv_path)

X = dataset.iloc[:, :-1]
y = dataset.iloc[:, -1].values

# -------------------------------------------------------
# One Hot Encoding
# -------------------------------------------------------

ct = ColumnTransformer(
    [('encoder', OneHotEncoder(drop='first'), ['State'])],
    remainder='passthrough'
)

X = ct.fit_transform(X)
X = np.array(X, dtype=float)

# -------------------------------------------------------
# Feature Scaling
# -------------------------------------------------------

scaler = StandardScaler()
X = scaler.fit_transform(X)

# -------------------------------------------------------
# Train Test Split
# -------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =======================================================
# SKLEARN MODEL
# =======================================================

sk_model = LinearRegression()
sk_model.fit(X_train, y_train)

sk_predictions = sk_model.predict(X_test)

# =======================================================
# CUSTOM LINEAR REGRESSION
# =======================================================

m = X_train.shape[0]
n = X_train.shape[1]

weights = np.zeros(n)
bias = 0

learning_rate = 0.01
epochs = 2000

for epoch in range(epochs):

    predictions = np.dot(X_train, weights) + bias

    dw = (1 / m) * np.dot(X_train.T, (predictions - y_train))
    db = (1 / m) * np.sum(predictions - y_train)

    weights -= learning_rate * dw
    bias -= learning_rate * db

custom_predictions = np.dot(X_test, weights) + bias

# =======================================================
# RESULTS
# =======================================================

print("=" * 70)
print("SCIKIT-LEARN MODEL")
print("=" * 70)

print("Intercept:")
print(sk_model.intercept_)

print("\nCoefficients:")
print(sk_model.coef_)

print("\nMSE:")
print(mean_squared_error(y_test, sk_predictions))

print("\nR2 Score:")
print(r2_score(y_test, sk_predictions))

print("\n")

print("=" * 70)
print("CUSTOM MODEL")
print("=" * 70)

print("Intercept:")
print(bias)

print("\nCoefficients:")
print(weights)

print("\nMSE:")
print(mean_squared_error(y_test, custom_predictions))

print("\nR2 Score:")
print(r2_score(y_test, custom_predictions))

# =======================================================
# COMPARISON
# =======================================================

print("\n")
print("=" * 70)
print("COMPARISON")
print("=" * 70)

print(f"{'Parameter':<15}{'Scikit-learn':>20}{'Custom':>20}")

print(f"{'Intercept':<15}{sk_model.intercept_:>20.4f}{bias:>20.4f}")

for i in range(len(weights)):
    print(
        f"{'Weight '+str(i+1):<15}"
        f"{sk_model.coef_[i]:>20.4f}"
        f"{weights[i]:>20.4f}"
    )

print("-" * 70)

print(f"{'MSE':<15}"
      f"{mean_squared_error(y_test, sk_predictions):>20.4f}"
      f"{mean_squared_error(y_test, custom_predictions):>20.4f}")

print(f"{'R2 Score':<15}"
      f"{r2_score(y_test, sk_predictions):>20.4f}"
      f"{r2_score(y_test, custom_predictions):>20.4f}")