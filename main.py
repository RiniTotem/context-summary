from logger import log
from storage.chat_store import get_last_chats
from storage.summary_store import load_summary, save_summary
from services.embedding_service import embed_text
from services.similarity import cosine_similarity
from services.summary_service import summarize_chat
from config import SIMILARITY_THRESHOLD

# Phase 1 + Phase 2 orchestration logic
def enhance_prompt(user_id: str, tab_id: str, user_prompt: str):
    log("Enhance endpoint triggered")

    existing_summary = load_summary(user_id, tab_id)

    if existing_summary:
        log("Embedding user prompt")
        prompt_embedding = embed_text(user_prompt, "query")

        log("Embedding existing summary")
        summary_embedding = embed_text(existing_summary, "passage")

        similarity = cosine_similarity(prompt_embedding, summary_embedding)

        # Reuse summary ONLY if similarity is acceptable and non-zero
        if similarity >= SIMILARITY_THRESHOLD and similarity != 0:
            log("Using existing summary as context")
            return existing_summary

        log("Similarity too low or zero - regenerating summary")

        log("Summary outdated - regenerating")

    # -------- PHASE 2 --------
    chat_history = get_last_chats("data/chat.json")
    summary = summarize_chat(chat_history)
    save_summary(user_id, tab_id, summary)

    return summary


if __name__ == "__main__":
    result = enhance_prompt(
        user_id="user123",
        tab_id="tabA",
        user_prompt="MutationObs"
    )
    print("\nFINAL CONTEXT USED:\n", result)