import requests
import json
import time


OLLAMA_URL = "http://host.docker.internal:11434/api/generate"
MODEL_NAME = "mistral"


def rewrite_email(original_text, tone="professional"):

    prompt = f"""
        You are a professional AI email rewriting assistant.

        Your task:
        Rewrite ONLY the provided email content in first person point of view.
        Do NOT create a template.
        Do NOT add placeholders like [Your Name], [Address], etc.
        Do NOT add extra header information.
        Do NOT repeat the subject inside the body.

        Tone required: {tone}

        Tone definitions:
        - professional → formal corporate language
        - friendly → warm, approachable, slightly casual
        - strict → firm, direct, authoritative
        - followup → polite reminder tone

        IMPORTANT RULES:
        1. Do NOT explain anything.
        2. Do NOT add extra commentary.
        3. Follow the format EXACTLY as shown.
        4. Do NOT add markdown formatting.

        Return output strictly and exactly in this format:

        Subject: <clear subject line>
        Summary: <1 short summary sentence>
        Body:
        <rewritten email content only>

        Email:
        {original_text}
        """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.2,
            "num_predict": 150
        }
    }

    try:
        start = time.time()
        response = requests.post(OLLAMA_URL, json=payload)
        print("LLM Time:", time.time() - start)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "").strip()
    except Exception as e:
        return f"Error contacting LLM: {str(e)}"

