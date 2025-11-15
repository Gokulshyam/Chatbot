from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st 

st.title("Gokul's chatbot")
input_text = st.text_input("please enter your queries")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","you are helpful gokul's ai chatbot"),
        ("user","user query: {query}")
    ]
)

# Use correct class
llm = Ollama(model="llama2")

output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"query": input_text}))
