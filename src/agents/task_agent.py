from src.llm_config import get_llm

def create_task_plan(goal):
    try:
        llm = get_llm()

        prompt = f"""
Create a practical business task plan.

Goal:
{goal}

Return:
1. Main Objective
2. Step-by-step Tasks
3. Priority Level
4. Estimated Time
5. Required Tools
6. Expected Output
"""

        return llm.invoke(prompt)
    except Exception as e:
        error_msg = str(e)
        if "connection" in error_msg.lower() or "refused" in error_msg.lower():
            return f"⚠️ LLM Service Error: Ollama is not running. Please start Ollama service first.\n\nTo fix this:\n1. Install Ollama from https://ollama.ai\n2. Run: ollama serve\n3. In another terminal: ollama pull gemma:2b\n\nAlternatively, you can configure a different LLM provider in src/llm_config.py"
        else:
            return f"Error: {error_msg}"