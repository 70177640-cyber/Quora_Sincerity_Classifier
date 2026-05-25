import streamlit as st
import joblib
import os

# 1. Page Configuration (Optional but looks professional)
st.set_page_config(page_title="Quora Sincerity Detector", page_icon="🔍")

# 2. Load the Model Safely
MODEL_PATH = "quora_model.pkl"

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        st.error(f"⚠️ Model file '{MODEL_PATH}' not found in the repository! Please ensure you uploaded it.")
        return None
    return joblib.load(MODEL_PATH)

model = load_model()

# 3. UI Layout
st.title("Quora Question Sincerity Detector")
st.write("Enter a question below to analyze whether it is sincere or insincere.")

question = st.text_area("Question", placeholder="Type your question here...")

# 4. Prediction Logic
if st.button("Check Sincerity"):
    if question.strip() == "":
        st.warning("Please enter a question.")
    elif model is None:
        st.error("Model could not be loaded. Check your repository.")
    else:
        # Vectorizer/Pipeline expects an iterable (like a list)
        prediction = model.predict([question])[0]

        if prediction == 0:
            st.success("✅ **Sincere Question**")
            st.info("This question looks safe and genuine.")
        else:
            st.error("❌ **Insincere Question**")
            st.warning("This question might be provocative, hateful, or disingenuous.")