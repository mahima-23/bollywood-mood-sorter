import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

reply = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Sort this into chill, hype, or sad. "
             "Answer with one word only: "
             "Slow acoustic guitar for a rainy morning",
)
print(reply.text)