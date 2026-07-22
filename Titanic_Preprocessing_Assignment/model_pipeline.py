import pandas as pd

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import OneHotEncoder

from sklearn.model_selection import cross_val_score

from sklearn.linear_model import LogisticRegression

from sklearn.tree import DecisionTreeClassifier

from sklearn.ensemble import RandomForestClassifier

# ==========================================================
# Load Dataset
# ==========================================================

import os
import pandas as pd

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "titanic.csv")

df = pd.read_csv(csv_path)

df = df[['Survived', 'Pclass', 'Sex', 'Age', 'Fare', 'Embarked']]

X = df.drop('Survived', axis=1)

y = df['Survived']

# ==========================================================
# Numerical Pipeline
# ==========================================================

numeric_features = ['Age', 'Fare']

numeric_transformer = Pipeline(

    steps=[

        ('imputer',
         SimpleImputer(strategy='mean')),

        ('scaler',
         StandardScaler())

    ]

)

# ==========================================================
# Categorical Pipeline
# ==========================================================

categorical_features = ['Sex', 'Embarked']

categorical_transformer = Pipeline(

    steps=[

        ('imputer',
         SimpleImputer(strategy='most_frequent')),

        ('encoder',
         OneHotEncoder(drop='first'))

    ]

)

# ==========================================================
# Combine Pipeline
# ==========================================================

preprocessor = ColumnTransformer(

    transformers=[

        ('num',
         numeric_transformer,
         numeric_features),

        ('cat',
         categorical_transformer,
         categorical_features)

    ],

    remainder='passthrough'

)

# ==========================================================
# Models
# ==========================================================

models = {

    "Logistic Regression":
        LogisticRegression(max_iter=1000),

    "Decision Tree":
        DecisionTreeClassifier(random_state=42),

    "Random Forest":
        RandomForestClassifier(random_state=42)

}

print("=" * 60)

print("MODEL COMPARISON")

print("=" * 60)

for name, model in models.items():

    pipeline = Pipeline(

        steps=[

            ('preprocessor',
             preprocessor),

            ('classifier',
             model)

        ]

    )

    scores = cross_val_score(

        pipeline,

        X,

        y,

        cv=5,

        scoring='accuracy'

    )

    print(name)

    print("Fold Accuracy :", scores)

    print("Average Accuracy :", round(scores.mean(), 4))

    print("-" * 60)