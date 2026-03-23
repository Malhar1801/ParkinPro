import librosa
import numpy as np

def extract_features(file):
    y, sr = librosa.load(file, sr=None)

    features = []

    # MFCC
    mfccs = np.mean(librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13).T, axis=0)
    features.extend(mfccs)

    # Chroma
    chroma = np.mean(librosa.feature.chroma_stft(y=y, sr=sr).T, axis=0)
    features.extend(chroma)

    # Spectral Contrast
    contrast = np.mean(librosa.feature.spectral_contrast(y=y, sr=sr).T, axis=0)
    features.extend(contrast)

    return np.array(features)