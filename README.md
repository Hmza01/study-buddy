# Study Buddy

An AI study assistant that turns your lecture notes into something you can actually learn from. Upload a PDF of your notes, then ask questions about it, get a summary, or generate a practice quiz.

Built for the **Build Your First AI App 2026** hackathon by Yasir Insights.

**Live app:** https://study-buddy-mchgwfgyucutmyboypsbs6.streamlit.app
**Demo video:** https://vimeo.com/1251690780?share=copy&fl=sv&fe=ci

## The problem

Students often have long lecture notes and limited time before a test. Reading everything again is slow, and it is hard to know whether you really understand the material. Study Buddy helps by condensing notes, answering questions from them, and testing you on them.

## Who it helps

Students who want to revise faster and check their understanding, especially those studying from their own PDF notes or slides.

## Features

- **Ask a question:** get an answer based only on your uploaded notes
- **Summarize:** get the key points of the notes as clear bullet points, with maths notation shown properly
- **Make a quiz:** generate 5 multiple choice questions with answers from your notes
- Loading indicator while the AI is working
- Automatic retry when the AI service is busy

## How AI is used

The app uses Google's **Gemini 4 Hydrogen** model (`gemini-4-hydrogen`) through the Gemini API, on the free tier. The text of the uploaded PDF is extracted and sent to the model together with an instruction (answer a question, summarize, or write a quiz). The model's response is shown in the app.

## Technologies used

- Python 3.11
- [Streamlit](https://streamlit.io) for the web interface and free hosting (Streamlit Community Cloud)
- [pypdf](https://pypdf.readthedocs.io) to read text from PDFs
- [google-genai](https://pypi.org/project/google-genai/) to call the Gemini API
- GitHub for source code

## Try it

### Option 1: Use the live app

Open the link at the top of this page, upload a PDF, and choose what you want to do.

### Option 2: Run it on your own computer

1. Clone the repository and open the folder:
   ```
   git clone https://github.com/Hmza01/study-buddy.git
   cd study-buddy
   ```
2. Create and activate a virtual environment (Windows):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the requirements:
   ```
   pip install -r requirements.txt
   ```
4. Get a free API key from [Google AI Studio](https://aistudio.google.com).
5. Create a file at `.streamlit/secrets.toml` containing:
   ```
   GEMINI_API_KEY = "your-key-here"
   ```
   This file is listed in `.gitignore`, so your key is never uploaded.
6. Run the app:
   ```
   streamlit run app.py
   ```
   It opens in your browser at `http://localhost:8501`.

## Limitations

- Works with PDFs that contain selectable text. Scanned PDFs (images of pages) will not work.
- Very long PDFs may be slow or exceed the model's limits.
- The free tier has rate limits, so the app can occasionally be busy. It retries automatically.
- Uploaded notes are sent to Google's Gemini API, so avoid uploading private or sensitive documents.

## My contribution

I am a computer engineering foundation student and this is my first AI project. I set up the development environment, wrote and tested the app, connected it to the Gemini API, handled errors such as busy-server responses, added a loading indicator, and deployed it on Streamlit Community Cloud.

**What I learned:** how to build a web app with Streamlit, how to call an AI model through an API, how to keep API keys secret using `.gitignore` and Streamlit secrets, how to use Git and GitHub, and how to handle errors like 503 responses with retries.

**AI-assisted development:** I used Claude (by Anthropic) as a guide while building this project, for step-by-step help with setup, code, and debugging. The app itself uses Google's Gemini model.

## Credits

- Gemini API by Google
- Streamlit, pypdf and google-genai are open-source libraries used under their own licenses