from langchain_ollama import ChatOllama

model_id="qwen2.5:3b"
url="http://localhost:11434"
llm=ChatOllama(
    model=model_id,
    url=url,
    temperature=0,
)
params={
    "max_new_tokens":50,
    "min_new_tokens":10,
    "temperature":0.5,
    "top_p":0.9,
    "top_k":50,
    
}
prompt="Explain RAG in simple words"

response=llm.invoke(prompt,params)
#print(type(response))
print(response.content)
#response type: <class 'langchain_core.messages.ai.AIMessage'>

