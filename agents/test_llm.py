# test.py

from llm import research_llm, coding_llm, review_llm

response = research_llm.invoke(
    "What is the capital of France?"
)

print(response.content)
    

response = coding_llm.invoke(
    "Explain AI agents in 3 lines."
)

print(response.content)

response = review_llm.invoke(
    "Review the following code for best practices: print('Hello, World!')"
)

print(response.content) 