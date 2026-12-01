import streamlit as st
from pypdf import PdfReader
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
MODELS = ["gemini-3.1-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]

@st.cache_data(show_spinner=False)
def call_ai(prompt, model):
    return client.models.generate_content(model=model, contents=prompt).text

def ask(prompt):
    problems = []
    with st.spinner("Thinking... this can take up to a minute"):
        for model in MODELS:
            try:
                return call_ai(prompt, model)
            except Exception as e:
                msg = str(e)
                if "429" in msg:
                    problems.append("limit")
                elif "503" in msg or "404" in msg:
                    problems.append("busy")
                else:
                    raise
    if all(p == "limit" for p in problems):
        return "The free daily limit has been reached. Please try again later."
    return "The AI service is busy right now. Please try again in a few minutes."

st.title("Study Buddy")
pdf = st.file_uploader("Upload your notes (PDF)", type="pdf")

if pdf:
    notes = "".join(p.extract_text() or "" for p in PdfReader(pdf).pages)[:30000]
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