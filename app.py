import streamlit as st
from googletrans import Translator

st.set_page_config(page_title="Language Translator", page_icon="🌐")

translator = Translator()

st.title("🌐 Language Translation Tool")

text = st.text_area("Enter Text")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de"
}

source = st.selectbox("Source Language", list(languages.keys()))
target = st.selectbox("Target Language", list(languages.keys()))

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter some text.")
    else:
        translated = translator.translate(
            text,
            src=languages[source],
            dest=languages[target]
        )
        st.success("Translated Text:")
        st.write(translated.text)