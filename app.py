import time
import streamlit as st
from pypdf import PdfReader
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODEL = "gemini-4-hydrogen"

def ask(prompt):
    with st.spinner("Thinking... this can take up to a minute"):
        for attempt in range(4):
            try:
                return client.models.generate_content(model=MODEL, contents=prompt).text
            except Exception as e:
                if "503" in str(e) or "429" in str(e):
                    time.sleep(3 * 2 ** attempt)
                else:
                    raise
    return "The AI is busy right now. Please try again in a minute."

st.title("Study Buddy")
pdf = st.file_uploader("Upload your notes (PDF)", type="pdf")

if pdf:
    notes = "".join(p.extract_text() or "" for p in PdfReader(pdf).pages)
    mode = st.radio("What do you want?", ["Ask a question", "Summarize", "Make a quiz"])
    if mode == "Ask a question":
        q = st.text_input("Your question")
        if q:
            st.write(ask(f"Answer using only these notes:\n{notes}\n\nQuestion: {q}"))
    elif mode == "Summarize":
        if st.button("Summarize"):
            st.write(ask(f"Summarize these notes in bullet points:\n{notes}"))
    else:
        if st.button("Generate quiz"):
            st.write(ask(f"Write 5 multiple choice questions with answers from these notes:\n{notes}"))