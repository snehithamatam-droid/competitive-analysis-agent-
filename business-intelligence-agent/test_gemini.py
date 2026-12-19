
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load API key
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Send a test prompt
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain business task planning in two simple sentences."
)

print("Gemini connection successful!")
print("Gemini response:")
print(response.text)
