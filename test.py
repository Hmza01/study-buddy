import tomllib
from google import genai

key = tomllib.load(open(".streamlit/secrets.toml", "rb"))["GEMINI_API_KEY"]
client = genai.Client(api_key=key)

for model in ["gemini-3.8-flash", "gemini-4-hydrogen"]:
    try:
        r = client.models.generate_content(model=model, contents="Say hi")
        print(model, "OK:", r.text[:50])
    except Exception as e:
        print(model, "ERROR:", str(e)[:300])