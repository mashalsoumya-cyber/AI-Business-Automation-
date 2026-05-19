from src.llm_config import get_llm

def summarize_meeting(notes):
    try:
        llm = get_llm()

        prompt = f"""
Summarize the following meeting notes.

Return output in this format:

1. Meeting Summary
2. Key Discussion Points
3. Decisions Taken
4. Action Items
5. Deadlines
6. Responsible Persons

Meeting Notes:
{notes}
"""

        return llm.invoke(prompt)
    except Exception as e:
        error_msg = str(e)
        if "connection" in error_msg.lower() or "refused" in error_msg.lower():
            return f"⚠️ LLM Service Error: Ollama is not running. Please start Ollama service first.\n\nTo fix this:\n1. Install Ollama from https://ollama.ai\n2. Run: ollama serve\n3. In another terminal: ollama pull gemma:2b\n\nAlternatively, you can configure a different LLM provider in src/llm_config.py"
        else:
            return f"Error: {error_msg}"