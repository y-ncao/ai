import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

try:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    models = client.models.list()
    # specific check for gpt-5 or 5.2 related names
    interesting_models = [m.id for m in models.data if "gpt" in m.id or "o1" in m.id]
    print("Available GPT models:")
    for m in sorted(interesting_models):
        print(m)
except Exception as e:
    print(e)
