# storage/chat_store.py


import json
from config import CHAT_LIMIT
from logger import log


# Fetch last N chats from chat.json.
def get_last_chats(file_path: str) -> str:
    log("Fetching last chat messages")

    with open(file_path, "r") as f:
        data = json.load(f)

    # ChatGPT export stores chats inside the `messages` key
    chats = data.get("messages", [])

    if not isinstance(chats, list):
        raise ValueError("Expected 'messages' to be a list in chat.json")

    recent = chats[-CHAT_LIMIT:]

    chat_history = ""
    for chat in recent:
        role = chat.get("role", "unknown").upper()
        content = chat.get("content", "")
        chat_history += f"{role}: {content}\n"

    log("Chat history constructed")
    return chat_history