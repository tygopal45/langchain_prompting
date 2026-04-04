from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# langchain's prompt template behaves here weirdly -> it directly prints {domain} and {topic} instead of replacing 
# them with the values we pass in invoke method. 

chat_template = ChatPromptTemplate.from_messages([
    # SystemMessage(content="You are a helpful {domain} expert."),
    # HumanMessage(content="Explain in simple terms, what is {topic} ?")

    ('system', "You are a helpful {domain} expert. Who keeps answers in 3-4 bullet points and very informative."),
    ('human', "Explain in simple terms, what is {topic} ?")
])

prompt = chat_template.invoke({'domain': "Cricket", 'topic': "Rohit Sharma"})

print(prompt)