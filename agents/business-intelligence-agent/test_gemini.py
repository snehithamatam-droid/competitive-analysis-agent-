import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("AQ.Ab8RN6LAUHPea6YnWo3Iw8cqCYZpASloITc_GeZslLiIJ3zMog")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what competitor research means in one simple sentence."
)

print(response.text)