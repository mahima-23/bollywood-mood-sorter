import os, time
from dotenv import load_dotenv
from google import genai

MODEL = "gemini-3.5-flash-lite"

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

PROMPTS = {
    "A_basic": "Sort this Bollywood song into chill, hype, or sad. "
               "Answer with one word only.",
    "B_detailed": (
        "You sort Bollywood songs by the main feeling a listener gets.\n"
        "chill = calm, relaxing, background.\n"
        "hype = energetic, makes you want to move or dance.\n"
        "sad = emotional, about loss, longing or goodbye.\n"
        "Ignore a cheerful sound if the meaning is sad.\n"
        "Answer with exactly one word: chill, hype, or sad."
    ),
        "C_fixed": (
        "You sort Bollywood songs by the main feeling a listener gets.\n"
        "chill = calm, soft, relaxed, or gently happy, even if upbeat.\n"
        "hype = high energy, party or dance floor, makes a crowd go wild.\n"
        "sad = about loss, longing, heartbreak or goodbye.\n"
        "Answer with exactly one word: chill, hype, or sad."
    ),
}

def ask(prompt, text):
    for _ in range(4):
        try:
            r = client.models.generate_content(
                model=MODEL, contents=f"{prompt}\n\nBollywood song: {text}")
            return r.text.strip().lower().strip(".")
        except Exception as e:
            print("retrying after error:", str(e)[:80])
            time.sleep(10)
    return "error"