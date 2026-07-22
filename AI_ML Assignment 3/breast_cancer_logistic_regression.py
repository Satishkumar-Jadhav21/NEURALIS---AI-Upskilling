import matplotlib.pyplot as plt

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay,
    classification_report,
    roc_curve,
    auc
)

# =====================================================
# STEP 1 : Load Dataset
# =====================================================

from sklearn.datasets import load_breast_cancer

data = load_breast_cancer()

X = data.data
y = data.target

X = data.data
y = data.target

print("=" * 60)
print("Dataset Shape")
print("=" * 60)

print("Features :", X.shape)
print("Target   :", y.shape)

# =====================================================
# STEP 2 : Train Test Split
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y

)

# =====================================================
# STEP 3 : Feature Scaling
# =====================================================

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)

# =====================================================
# STEP 4 : Train Logistic Regression
# =====================================================

model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

# =====================================================
# STEP 5 : Prediction
# =====================================================

y_pred = model.predict(X_test)

y_prob = model.predict_proba(X_test)[:,1]

# =====================================================
# STEP 6 : Confusion Matrix
# =====================================================

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix\n")

print(cm)

disp = ConfusionMatrixDisplay(

    confusion_matrix=cm,

    display_labels=data.target_names

)

disp.plot()

plt.title("Confusion Matrix")

plt.show()

# =====================================================
# STEP 7 : Classification Report
# =====================================================

print("\nClassification Report\n")

print(

    classification_report(

        y_test,

        y_pred,

        target_names=data.target_names

    )

)

# =====================================================
# STEP 8 : ROC Curve
# =====================================================

fpr, tpr, thresholds = roc_curve(

    y_test,

    y_prob

)

roc_auc = auc(

    fpr,

    tpr

)

plt.figure(figsize=(8,6))

plt.plot(

    fpr,

    tpr,

    label=f"AUC = {roc_auc:.3f}"

)

plt.plot(

    [0,1],

    [0,1],

    linestyle="--"

)

plt.xlabel("False Positive Rate")

plt.ylabel("True Positive Rate")

plt.title("ROC Curve")

plt.legend()

plt.grid()

plt.show()

print("\nAUC Score :", roc_auc)