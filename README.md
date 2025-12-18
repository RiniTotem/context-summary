# Velocity Context System

A simple context and summary system for prompt enhancement.

## What this does

- Stores recent chat messages
- Creates a short summary using Gemini
- Reuses the summary if it still matches the new prompt
- Regenerates the summary if similarity is low

## Flow

1. User sends a prompt
2. System checks if a summary exists for the user and tab
3. If no summary exists, a new one is created
4. If summary exists:

   - Embed the prompt and the summary
   - Calculate cosine similarity
   - If similarity is high, reuse the summary
   - If similarity is low or zero, create a new summary and overwrite the old one

## Tech Used

- Python
- Gemini (for summarization)
- NVIDIA Embedding API (for similarity)
- JSON + text files for storage

## How to Run

Step 1: Setup the credentials and threshold values in config.py

```bash
# ========= API CONFIG =========
NVIDIA_API_URL = "https://integrate.api.nvidia.com/v1/embeddings"
NVIDIA_MODEL = "nvidia/llama-3.2-nemoretriever-1b-vlm-embed-v1" # or any other model you want to use
NVIDIA_API_KEY = "YOUR_API_KEY"


GEMINI_MODEL = "gemini-2.5-flash" # or any other model you want to use
GEMINI_API_KEY = "YOUR_API_KEY"


# ========= SYSTEM CONFIG =========
SIMILARITY_THRESHOLD = 0.75
CHAT_LIMIT = 10
DATA_DIR = "data"
SUMMARY_DIR = "summaries"
```

Step 2:

```bash
python main.py
```

## Notes

- Each user + tab has its own summary
- Summaries are overwritten when context changes
- Designed to be lightweight and low-latency
- Checkout the flowchart over [here](https://shorturl.at/Erbx3)
