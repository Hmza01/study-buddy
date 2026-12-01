import tomllib
from google import genai

key = tomllib.load(open(".streamlit/secrets.toml", "rb"))["GEMINI_API_KEY"]
client = genai.Client(api_key=key)

skip = ["embed", "image", "tts", "live", "audio", "veo", "imagen"]
for m in client.models.list():
    name = m.name.replace("models/", "")
    if "gemini" not in name or any(s in name for s in skip):
        continue
    try:
        client.models.generate_content(model=name, contents="Say hi")
        print("OK  ", name)
    except Exception as e:
        print("FAIL", name, str(e)[:60])