from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

from dotenv import load_dotenv

load_dotenv()

# chat template
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful customer support agent."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{input}"),
])

chat_history = []

# load chat history
with open("chat_history.txt") as f:
    chat_history.extend(f.readlines())
    # what does extend do ? # it adds the elements of the list to the existing list
    # instead of adding the list itself as a single element.


# crate prompt
prompt = chat_template.invoke({'chat_history': chat_history, 'input': "Where is my refund ?"})

print(prompt)