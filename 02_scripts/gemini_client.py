# FILE: /home/mfsli1/aiui2/02_scripts/gemini_client.py
import os
import google.generativeai as genai
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path.home() / "aiui2" / "01_secrets" / ".env")

class GeminiHelper:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=api_key)

    def generate_insight(self, prompt):
        available_models = []
        try:
            for m in genai.list_models():
                if 'generateContent' in m.supported_generation_methods:
                    if any(x in m.name.lower() for x in ["embed", "tts", "aqa"]): continue
                    available_models.append(m.name)
            # Prioritize Flash models
            available_models.sort(key=lambda x: ("flash" not in x.lower(), "gemma" in x.lower()))
        except Exception as e:
            print(f"  [!] Discovery Error: {e}")
            return ""

        for model_name in available_models:
            try:
                print(f"  [>] Trying: {model_name}")
                model = genai.GenerativeModel(model_name)
                response = model.generate_content(prompt)
                if response and hasattr(response, 'text'):
                    if "<<<FILE_START>>>" in response.text:
                        print(f"  [✔] Protocol Valid via {model_name}")
                        return response.text
            except Exception as e:
                continue
        return ""