# services/summary_service.py

from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL
from logger import log

# Client reads API key from env OR pass explicitly
client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
You are a summarization engine for a prompt enhancement system.
Your job is NOT to explain concepts.
Your job is to compress the recent conversation into a concise, factual state summary
that can be reused to enhance future prompts.
Rules:
- Focus ONLY on the user's intent, task, constraints, and preferences.
- Do NOT include explanations, examples, or assistant reasoning.
- Do NOT repeat the conversation.
- Be concise, neutral, and factual.
- If something is unknown or unclear, state it explicitly.
Output format (MANDATORY):
User Intent:
<one sentence>
Current Task:
<one sentence>
Constraints:
<bullet points or "None specified">
Preferences:
<bullet points or "None specified">
Open Questions:
<bullet points or "None">
"""

def summarize_chat(chat_history: str) -> str:
    log("Generating summary using Gemini")

    full_prompt = SYSTEM_PROMPT + "\n\nCHAT HISTORY:\n" + chat_history

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=full_prompt
    )

    summary = response.text.strip()
    log("Summary generated successfully")

    return summary
