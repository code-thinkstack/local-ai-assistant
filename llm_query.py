import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_llm(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "gemma2:2b",
            "prompt": prompt,
            "stream": False
        }
    )

    response.raise_for_status()

    return response.json()["response"]