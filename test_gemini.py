
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("ERROR: Gemini API key not found.")
else:
    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Say Hello StudyMate AI!"
        )

        print("SUCCESS! Gemini is working.")
        print(response.text)

    except Exception as e:
        print("GEMINI ERROR:", str(e))
