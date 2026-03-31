import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

import matplotlib.pyplot as plt
import seaborn as sns

# Ensure model folder exists
os.makedirs("models", exist_ok=True)

# Load dataset
data = pd.read_csv("data/data.csv")

# Clean dataset
data = data.drop(columns=['id', 'Unnamed: 32'], errors='ignore')
data['diagnosis'] = data['diagnosis'].map({'M': 0, 'B': 1})

# Split data
X = data.drop('diagnosis', axis=1)
y = data['diagnosis']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Save model
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

# Feature importance graph
importances = model.feature_importances_

plt.figure(figsize=(10,6))
sns.barplot(x=importances, y=X.columns)
plt.title("Feature Importance")
plt.tight_layout()
plt.savefig("feature_importance.png")

print("Model + graph saved successfully!")