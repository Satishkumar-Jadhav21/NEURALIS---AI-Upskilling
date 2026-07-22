import pandas as pd

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split

# ==========================================================
# STEP 1 : Load Dataset
# ==========================================================

import os
import pandas as pd

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "titanic.csv")

df = pd.read_csv(csv_path)

# ==========================================================
# STEP 2 : Select Required Columns
# ==========================================================

df = df[['Survived', 'Pclass', 'Sex', 'Age', 'Fare', 'Embarked']]

print("=" * 50)
print("First Five Rows")
print("=" * 50)

print(df.head())

# ==========================================================
# STEP 3 : Missing Values
# ==========================================================

print("\nMissing Values")

print(df.isnull().sum())

# ==========================================================
# STEP 4 : Handle Missing Values
# ==========================================================

df['Age'] = df['Age'].fillna(df['Age'].mean())

df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

print("\nMissing Values After Imputation")

print(df.isnull().sum())

# ==========================================================
# STEP 5 : Label Encoding
# ==========================================================

label = LabelEncoder()

df['Sex'] = label.fit_transform(df['Sex'])

print("\nSex Column After Label Encoding")

print(df[['Sex']].head())

# ==========================================================
# STEP 6 : One Hot Encoding
# ==========================================================

X = df.drop('Survived', axis=1)

y = df['Survived']

ct = ColumnTransformer(
    transformers=[
        ('encoder',
         OneHotEncoder(drop='first'),
         ['Embarked'])
    ],
    remainder='passthrough'
)

X = ct.fit_transform(X)

# ==========================================================
# STEP 7 : Feature Scaling
# ==========================================================

scaler = StandardScaler()

X[:, -2:] = scaler.fit_transform(X[:, -2:])

# ==========================================================
# STEP 8 : Train Test Split
# ==========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Shape :", X_train.shape)

print("Testing Shape  :", X_test.shape)

print("\nPreprocessing Completed Successfully")