# services/embedding_service.py

import requests
from config import NVIDIA_API_URL, NVIDIA_API_KEY, NVIDIA_MODEL
from logger import log

#Generate embeddings for the given text using NVIDIA API
def embed_text(text: str, input_type: str = "query") -> list:    
    log("Embedding text using NVIDIA embedding API")

    headers = {
        "Authorization": f"Bearer {NVIDIA_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": NVIDIA_MODEL,
        "input": [text],
        "input_type": input_type
    }

    response = requests.post(NVIDIA_API_URL, headers=headers, json=payload)
    response.raise_for_status()

    embedding = response.json()["data"][0]["embedding"]
    log("Embedding generated successfully")

    return embedding