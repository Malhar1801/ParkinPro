import streamlit as st
from src.predict import predict

st.title("🎤 Parkinson’s Detection using Voice")

st.write("Upload or record a voice sample")

# Upload file
uploaded_file = st.file_uploader("Upload .wav file", type=["wav"])

# Record audio
audio_value = st.audio_input("Record your voice")

file_path = None

if uploaded_file:
    st.audio(uploaded_file)
    with open("temp.wav", "wb") as f:
        f.write(uploaded_file.getbuffer())
    file_path = "temp.wav"

elif audio_value:
    with open("temp.wav", "wb") as f:
        f.write(audio_value.getbuffer())
    file_path = "temp.wav"

# Prediction
if file_path:
    if st.button("Predict"):
        prediction, prob = predict(file_path)

        st.write("Confidence:", prob)

        if prediction == 1:
            st.error("⚠ Parkinson’s Detected")
        else:
            st.success("✅ Healthy")

st.warning("This is not a medical diagnosis.")