import os 
import streamlit as st
from crewai import Agent, Task, Crew, Process, LLM

st.header("🤖Agentes para estudo📚")
st.write("Informe o tema e gere o material para estudar:")

tema = st.text_input("Rema de estudo:",placeholder="Ex: Algoritmos")
objetivo = st.text_input("Objetivos:",placeholder="Ex: Entender conceitos")

executar = st.button("Gerar material")
api_key = 'CHAVE_API'

if executar:
    llm = LLM(
        model="groq/llama-3.3-70b-versatile",
        api_key=api_key,
        temperature=0.3
        # temperature: define o nivel de criaatvidade
        # menor ou igual a 0.3 mais deterministico
        # entre 0.4 e 0.7 equilibrado para explicações
        # maior que 0.7 mais criatividade e menos previsivel 
    )