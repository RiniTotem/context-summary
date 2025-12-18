"""

Phase 1: Using with enhance endpoint

Step 1: User enters a prompt to enhance and clicks enhance
Step 2: Check if summary exists for that user_id and tab_id
Step 3: If summary does not exist, do Phase 1 to create it
Step 4: If summary exists
            - Embed the user prompt using API_URL = "https://integrate.api.nvidia.com/v1/embeddings"     
                headers = {
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": "nvidia/llama-3.2-nemoretriever-1b-vlm-embed-v1",
                    "input": [text],
                    "input_type": "query"   # "passage" or "query"
                }
            - Find cosine similarity between prompt embedding and summary embedding
            - If cosine similarity >= threshold (0.75)
                - context == summary
            - If cosine similarity < threshold (0.75)
                - Perform Phase 1 to create a new summary and overwrite existing summary file
"""

"""

Phase 2: Create Chat Summary

Step 1: Get last 10 chats from chat.json file the parameters to get are "role" and "content"
Step 2: Append that to a string variable called chat_history
Step 3: Summarize the chat_history using Gemini API gemini-2.5-flash model with system prompt: 
            "You are a summarization engine for a prompt enhancement system.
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
            The summary must be short, structured, and suitable for reuse."
Step 4: Save the summary to a file called summary_<user_id>_<tab_id>.txt
Step 5: Embed the summary using API_URL = "https://integrate.api.nvidia.com/v1/embeddings"     
                headers = {
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": "nvidia/llama-3.2-nemoretriever-1b-vlm-embed-v1",
                    "input": [text],
                    "input_type": "query"   # "passage" or "query"
                }
"""