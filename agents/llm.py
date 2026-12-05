from langchain_ollama import ChatOllama 

research_llm = ChatOllama(
    model="qwen2.5:7b"
)

coding_llm = ChatOllama(
    model="qwen2.5:7b"
)

review_llm = ChatOllama(
    model="llama3:latest"
)