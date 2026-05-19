import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from src.llm_config import get_llm

VECTOR_DB_PATH = "vector_db"

def process_pdf(pdf_path):
    try:
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = splitter.split_documents(documents)

        embeddings = OllamaEmbeddings(model="gemma3:1b")

        Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            persist_directory=VECTOR_DB_PATH
        )

        return "PDF processed successfully. Now you can ask questions."
    except Exception as e:
        error_msg = str(e)
        if "connection" in error_msg.lower() or "refused" in error_msg.lower():
            return f"⚠️ LLM Service Error: Ollama is not running. Please start Ollama service first.\n\nTo fix this:\n1. Install Ollama from https://ollama.ai\n2. Run: ollama serve\n3. In another terminal: ollama pull gemma:2b"
        else:
            return f"Error processing PDF: {error_msg}"

def ask_document(question):
    try:
        if not os.path.exists(VECTOR_DB_PATH):
            return "Please upload and process a PDF first."

        embeddings = OllamaEmbeddings(model="gemma3:1b")

        vectorstore = Chroma(
            persist_directory=VECTOR_DB_PATH,
            embedding_function=embeddings
        )

        docs = vectorstore.similarity_search(question, k=3)

        if not docs:
            return "No relevant information found in the document."

        context = "\n\n".join([doc.page_content for doc in docs])

        llm = get_llm()

        prompt = f"""
You are an AI document assistant.

Answer ONLY using the provided document context.

Document Context:
{context}

Question:
{question}

Give a clear professional answer.
"""

        return llm.invoke(prompt)
    except Exception as e:
        error_msg = str(e)
        if "connection" in error_msg.lower() or "refused" in error_msg.lower():
            return f"⚠️ LLM Service Error: Ollama is not running. Please start Ollama service first.\n\nTo fix this:\n1. Install Ollama from https://ollama.ai\n2. Run: ollama serve\n3. In another terminal: ollama pull gemma:2b"
        else:
            return f"Error: {error_msg}"