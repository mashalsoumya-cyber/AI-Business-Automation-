from src.llm_config import get_llm

def generate_email(purpose, receiver, tone):
    try:
        llm = get_llm()

        prompt = f"""
Write a professional email.

Purpose:
{purpose}

Receiver:
{receiver}

Tone:
{tone}

Format:
Subject:
Email Body:
"""

        return llm.invoke(prompt)
    except Exception as e:
        error_msg = str(e)
        if "connection" in error_msg.lower() or "refused" in error_msg.lower():
            return f"⚠️ LLM Service Error: Ollama is not running. Please start Ollama service first.\n\nTo fix this:\n1. Install Ollama from https://ollama.ai\n2. Run: ollama serve\n3. In another terminal: ollama pull gemma:2b\n\nAlternatively, you can configure a different LLM provider in src/llm_config.py"
        else:
            return f"Error: {error_msg}"