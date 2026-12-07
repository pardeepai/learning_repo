# pip install langchain langchain-ollama
from langchain_ollama import ChatOllama

MODEL_ID = "qwen2.5:3b"


def invoke_llm(model_id: str) -> str:
    llm = ChatOllama(
        model=model_id,
        temperature=0,
    )

    response = llm.invoke("Explain RAG in simple words")
    return response.content


if __name__ == "__main__":
    answer = invoke_llm(MODEL_ID)
    print(answer)