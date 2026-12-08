import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Crescimento do Python e do Java ao Longo dos Anos",
    layout="wide"
)

@st.cache_data
def carregar_dados():
    tabela = pd.read_csv("Dados.csv")
    return tabela

st.title("Crescimento do Python e do Java ao Longo dos Anos")
st.subheader("Um projeto feito por: Kaio372-ops")

st.write("---")
st.header("Crescimento do Python e do Java desde 2004 até o Presente Momento")
dados = carregar_dados()
st.line_chart(dados, x="Time", y=["Python", "Java"])
st.write("Fonte: Google")
