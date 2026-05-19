import os

class FallbackLLM:
    def invoke(self, prompt):
        return (
            "⚠️ No LLM is currently available.\n\n"
            "Please configure one of the following:\n"
            "1. Set OPENAI_API_KEY and install the OpenAI client.\n"
            "2. Install and run Ollama, then set OLLAMA_MODEL if needed.\n"
            "\nPrompt sent to LLM:\n" + prompt[:1000]
        )

class LLMWrapper:
    def __init__(self, llm):
        self.llm = llm

    def invoke(self, prompt):
        if hasattr(self.llm, "invoke"):
            return self.llm.invoke(prompt)
        if hasattr(self.llm, "predict"):
            return self.llm.predict(prompt)
        if hasattr(self.llm, "__call__"):
            return self.llm(prompt)
        if hasattr(self.llm, "generate"):
            result = self.llm.generate([prompt])
            if result and hasattr(result, "generations"):
                gens = result.generations
                if gens and gens[0] and gens[0][0]:
                    return gens[0][0].text
            return str(result)
        raise RuntimeError("The configured LLM does not support invoke/predict/call/generate.")


def get_llm():
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if openai_api_key:
        try:
            from langchain.chat_models import ChatOpenAI

            return LLMWrapper(
                ChatOpenAI(model_name="gpt-3.5-turbo", openai_api_key=openai_api_key)
            )
        except Exception:
            pass

    try:
        from langchain_ollama import OllamaLLM
    except Exception:
        OllamaLLM = None

    if OllamaLLM is not None:
        model_name = os.getenv("OLLAMA_MODEL", "gemma3:1b")
        ollama_kwargs = {}
        server_url = os.getenv("OLLAMA_SERVER_URL")
        if server_url:
            ollama_kwargs["base_url"] = server_url
        return LLMWrapper(OllamaLLM(model=model_name, **ollama_kwargs))

    return LLMWrapper(FallbackLLM())