from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

from tools import calculate, get_employee_info


load_dotenv()

print("Creating model...")

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

print("Creating agent...")

agent = create_agent(
    model=model,
    tools=[
        calculate,
        get_employee_info
    ]
)

print("Agent ready! Type 'exit' to quit.")


while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    })

    content = response["messages"][-1].content

    if isinstance(content, list):
        print("Agent:", content[0]["text"])
    else:
        print("Agent:", content)