import pickle
import numpy as np
from features import extract_features

model = pickle.load(open("../models/model.pkl", "rb"))

def predict(file):
    features = extract_features(file)
    features = features.reshape(1, -1)

    prediction = model.predict(features)
    probability = model.predict_proba(features)

    return prediction[0], probability