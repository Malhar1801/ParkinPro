import streamlit as st
from src.predict import predict

st.set_page_config(page_title="Parkinson’s Voice Test", page_icon="🧠", layout="wide")

if "page" not in st.session_state:
    st.session_state.page = "home"

page = st.session_state.page

st.markdown(
    """
    <style>
    body {
        background: #020203;
        color: #f4f7ff;
    }
    .stApp {
        background: transparent;
    }
    .css-1offfwp {
        background-color: transparent;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 12px;
        padding: 10px 24px;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #174f7e;
        color: white;
    }
    .custom-card {
        background: #11151f;
        border-radius: 20px;
        padding: 26px;
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35);
        border: 1px solid rgba(255, 255, 255, 0.06);
    }
    .section-title {
        color: #a3c4ff;
    }
    .small-note {
        color: #9ab8ff;
        font-size: 0.95rem;
    }
    .tag {
        display: inline-block;
        color: #88b7ff;
        font-weight: 700;
        margin-bottom: 12px;
    }
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: #f4f7ff;
    }
    .stMarkdown p {
        color: #d7e3ff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if page == "home":
    st.markdown("# Parkinson’s Voice Test")
    st.markdown("### Professional health monitoring with secure voice analysis")

    st.markdown("<div class='tag'>Healthcare AI</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='custom-card'>"
        "<strong>Parkinson’s voice monitoring</strong> helps identify subtle speech changes associated with early-stage neurological impact. "
        "This tool demonstrates how voice data can support clinical research and patient monitoring."
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown("---")

    st.markdown("## What is Parkinson’s disease?")
    st.write(
        "Parkinson’s disease is a progressive nervous system disorder that affects movement, speech, and coordination. "
        "Changes in voice quality, pitch, and clarity can be important signals."
    )

    st.markdown("## How our app works")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 1. Record or upload")
        st.write("Submit a WAV voice sample for analysis.")
    with col2:
        st.markdown("### 2. Analyze voice features")
        st.write("We extract speech characteristics to evaluate health indicators.")
    with col3:
        st.markdown("### 3. See confidence score")
        st.write("Receive a clear percentage-driven score and health signal. ")

    st.markdown("<div class='custom-card'>If you are new to Parkinson’s voice detection, this app is an educational demo; please consult professionals for diagnosis.</div>", unsafe_allow_html=True)
    st.markdown("<p class='small-note'>Note: This is not a medical diagnosis. Use the score for demonstration only.</p>", unsafe_allow_html=True)

    if st.button("Start Test"):
        st.session_state.page = "test"

else:
    st.markdown("# Voice Test")
    st.markdown("### Upload or record your voice sample")
    st.markdown(
        "<div class='custom-card'>"
        "<strong>How to test:</strong> Upload a 3-5 second WAV sample or record directly in your browser, then click the score button."
        "</div>",
        unsafe_allow_html=True,
    )

    if st.button("Back to Home"):
        st.session_state.page = "home"
        st.experimental_rerun()

    uploaded_file = st.file_uploader("Upload a WAV file", type=["wav"])
    audio_value = st.audio_input("Record your voice sample")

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

    if file_path:
        if st.button("Generate Confidence Score"):
            prediction, confidence = predict(file_path)
            confidence_pct = confidence * 100
            st.metric("Confidence", f"{confidence_pct:.2f}%")
            if prediction == 1:
                st.error("⚠️ Parkinson’s Detected")
            else:
                st.success("✅ Healthy voice sample")

    st.warning("This is not a medical diagnosis. Use results for demonstration only.")


