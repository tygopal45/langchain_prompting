from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# for contextual conversation, we need to maintain a chat history
chat_history : list[BaseMessage] = [
    SystemMessage(content="You are a helpful assistant.")
]

while True:
    user_input = input("You: ")

    # appending user input to chat history
    chat_history.append(HumanMessage(content=user_input))

    if user_input.lower() == "exit":
        break
    # result = model.invoke(user_input)
    # we will send complete chat history now
    result = model.invoke(chat_history)

    # appending AI response to chat history
    chat_history.append(AIMessage(content=result.content))

    print("AI: ", result.content)

print(chat_history)