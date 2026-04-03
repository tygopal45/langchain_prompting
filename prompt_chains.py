from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, load_prompt

import streamlit as st

load_dotenv()

st.header("Research Assistant")

# user_input = st.text_input("Enter your Prompt")

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Select...",
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

style_input = st.selectbox(
    "Select Explanation Style",
    [
        "Beginner-Friendly",
        "Technical",
        "Code-Oriented",
        "Mathematical"
    ]
)

length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)"
    ]
)

template = load_prompt("prompt_template.json")

# CALLING invoke SINGLE TIME ONLY

# prompt = template.invoke({
#     "paper_input": paper_input, 
#     "style_input": style_input, 
#     "length_input": length_input
# })

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

if st.button("Generate"):
    chain = template | model
    result = chain.invoke({
        "paper_input": paper_input, 
        "style_input": style_input, 
        "length_input": length_input
    })
    # result = model.invoke(prompt)
    st.write(result.content)
