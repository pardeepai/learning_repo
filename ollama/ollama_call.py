from langchain_ollama import ChatOllama
model="qwen2.5:3b"
prompt="The future of artificial intelligence is"
params={
    "max_new_tokens": 50,
    "min_new_tokens":10,
    "temperature":0.5,
    "top_p":0.9,
    "top_k":50,
}
def call_llm(prompt:str,model:str="ollama",params:dict={}):
    
   llm=ChatOllama(
       model=model,
   )
   
   response=llm.invoke(prompt,params)
   return response.content

print(call_llm(prompt, model, params))

