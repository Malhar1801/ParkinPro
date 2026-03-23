import os
import numpy as np
from .features import extract_features
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle

X = []
y = []

# Parkinson's files
for file in os.listdir("../data/parkinsons"):
    path = "../data/parkinsons/" + file
    features = extract_features(path)
    X.append(features)
    y.append(1)

# Healthy files
for file in os.listdir("../data/healthy"):
    path = "../data/healthy/" + file
    features = extract_features(path)
    X.append(features)
    y.append(0)

X = np.array(X)
y = np.array(y)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
os.makedirs("../models", exist_ok=True)
pickle.dump(model, open("../models/model.pkl", "wb"))

print("Model trained and saved!")