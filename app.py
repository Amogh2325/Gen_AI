from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#creating my prompts
prompt = ChatPromptTemplate.from_messages(
    [
       ("system","you are helpful assistant, please respond to the question"),
       ("user","Question:{question}")
    ]
)

#Frontend using streamlit

st.title("ChatGpt")
input_text = st.text_input("Enter Your Question here:")

#ollama and LLM model integration
llm = Ollama(model="gemma2:latest")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
    