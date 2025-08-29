import streamlit as st
import pandas as pd 
from database import criar_tabela, inserir_funcionario, listar_funcionarios

criar_tabela()

st.set_page_config(page_title="Cadastro de Funcionários", page_icon="🧑‍💼")

st.title("Cadastro de Funcionários")

with st.form("funcionario_form", clear_on_submit=True):
    nome = st.text_input("Nome")
    cargo = st.text_input("Cargo")
    email = st.text_input("Email")
    submit = st.form_submit_button("Cadastrar")

    if submit:
        if nome and cargo and email:
            try:
                inserir_funcionario(nome, cargo, email)
                st.success("Funcionário cadastrado com sucesso!")
            except Exception as e:
                st.error(f"Erro ao cadastrar funcionário: {e}")
        else:
            st.warning("Por favor, preencha todos os campos.")

st.subheader("Lista de Funcionários")

dados = listar_funcionarios()
if dados:
    df = pd.DataFrame(dados, columns=["ID", "Nome", "Cargo", "Email"])
    st.dataframe(df, use_container_width=TrueS)