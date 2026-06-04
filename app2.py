import streamlit as st

import openai
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate 
from langchain_core.output_parsers import StrOutputParser

import os 
from dotenv import load_dotenv

load_dotenv()

# langsmith tracking
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ['LANGCHAINN_TRACKING_V2']="true"

os.environ['LANGCHAIN_PROJECT']="Simple Q&A ChatBot with Ollama"


# define prompt template

prompt=ChatPromptTemplate.from_messages([
    ("system","you are a helpful assistant"),
    ("user","Question:{question}")
])

# Title of the app
st.title("Enhanced Q&A chatbot with Ollama")

def generate_response(question,llm,temperature,max_tokens):
    llm=Ollama(model=llm)
    output_parser=StrOutputParser()
    chain=prompt | llm 
    answer=chain.invoke({'question':question})
    return answer

# Dropdown for selection of model
llm=st.sidebar.selectbox("Select an google gemma models",["llama3.2:latest ","gemma2:latest ","mistral"])

# Adjust response parameters
temperature=st.sidebar.slider("Temperature",min_value=0.0,max_value=1.0,value=0.7)
max_tokens=st.sidebar.slider("Max Tokens",min_value=50,max_value=300,value=150)

# Define the main interfaces
st.write("Go ahead and ask any question")
user_input=st.text_input("You:")

if user_input:
    response=generate_response(user_input,llm,temperature,max_tokens)
    st.write(response)
else:
    st.write("Please provide the query...")

