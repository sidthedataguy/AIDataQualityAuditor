from langchain_ollama import OllamaLLM

# Connect to your installed Llama 3.2 model
llm = OllamaLLM(model="llama3.2:1b")

try:
    response = llm.invoke("Hello! Are you ready to audit some data?")
    print(f"Llama Response: {response}")
except Exception as e:
    print(f"Connection failed: {e}")