# storage/summary_store.py

import os
from logger import log
from services.embedding_service import embed_text

def summary_path(user_id: str, tab_id: str) -> str:
    return f"summaries/summary_{user_id}_{tab_id}.txt"

def load_summary(user_id: str, tab_id: str) -> str | None:
    path = summary_path(user_id, tab_id)

    if not os.path.exists(path):
        log("No existing summary found")
        return None

    log("Existing summary loaded")
    return open(path).read()

def save_summary(user_id: str, tab_id: str, summary: str):
    os.makedirs("summaries", exist_ok=True)

    path = summary_path(user_id, tab_id)
    summary_embed = embed_text(summary, "query")
    with open(path, "w") as f:
        f.write(summary)
        f.write("\n")  # Ensure newline at end
        #f.write(str(summary_embed))

    log("Summary saved to file")