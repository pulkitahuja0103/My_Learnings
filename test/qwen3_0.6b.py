import ollama

response = ollama.chat(
    model="qwen3",
    messages=[
        {"role": "user", "content": "Explain what is LangGraph"}
    ]
)

print(response["message"]["content"])