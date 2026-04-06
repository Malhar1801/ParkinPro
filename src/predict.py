import pickle
import numpy as np
import os
from .features import extract_features

model_path = os.path.join(os.path.dirname(__file__), "../models/model.pkl")
model = pickle.load(open(model_path, "rb"))

def predict(file):
    features = extract_features(file)
    features = features.reshape(1, -1)

    prediction = model.predict(features)
    probability = model.predict_proba(features)[0]
    confidence = float(probability[prediction[0]])

    return prediction[0], confidence