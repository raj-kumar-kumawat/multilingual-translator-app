# multilingual_translator_ui.py

import streamlit as st
from transformers import pipeline

# Title
st.title("🌍 Multilingual Translator App")

# Language options (sample, can be expanded)
language_pairs = {
    "English to French": "Helsinki-NLP/opus-mt-en-fr",
    "English to German": "Helsinki-NLP/opus-mt-en-de",
    "French to English": "Helsinki-NLP/opus-mt-fr-en",
    "Spanish to English": "Helsinki-NLP/opus-mt-es-en"
}

# Sidebar settingsstreamlit hello
st.sidebar.header("Settings")
selected_pair = st.sidebar.selectbox("Select Language Pair", list(language_pairs.keys()))
model_name = language_pairs[selected_pair]
                                                                                                                                                                                                                                                                                                                                                                                                                                             
# Load translation pipeline
# @st.cache_resource(show_spinner=True)
# def load_translator(model_name):
#     return pipeline(
#         task="translation",
#         model=model_name,
#         framework="pt"
    # )

@st.cache_resource
def load_translator(model_name):
    try:
        translator = pipeline(
    "translation",
    model=model_name
)
        return translator
    except Exception as e:
        st.error(e)
        st.stop()
translator = load_translator(model_name)
# st.write("App is working!")

# Input
input_text = st.text_area("Enter text to translate:", height=200)

# Translate
if st.button("Translate") and input_text.strip():
    with st.spinner("Translating..."):
        try:
            result = translator(
    input_text,
    max_length=512,
    truncation=True
)[0]["translation_text"]
            st.success("Translation complete!")
            st.markdown("### 🔄 Translated Text:")
            st.code(result, language='text')
        except Exception as e:
            st.error(f"Error: {e}")
else:
    st.info("Enter some text and click 'Translate' to begin.")

# Footer
st.markdown("---")
st.markdown("Created using Hugging Face Transformers and Streamlit.")
