import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Dashboard de Qualidade", layout="wide")

@st.cache_data
def load_data():
    np.random.seed(42)
    dates = pd.date_range(start="2023-01-01", periods=30, freq="D")
    devs = ["Alice", "Bob", "Carlos", "Diana"]
    
    df = pd.DataFrame({
        "Data": np.random.choice(dates, 100),
        "Desenvolvedor": np.random.choice(devs, 100),
        "Linhas_Adicionadas": np.random.randint(10, 500, 100),
        "Linhas_Removidas": np.random.randint(0, 200, 100),
        "Bugs_Gerados": np.random.randint(0, 5, 100)
    })
    return df.sort_values("Data").reset_index(drop=True)

df = load_data()

st.title("Dashboard do Engenheiro de Qualidade")

st.sidebar.header("Filtros")
dev_selecionado = st.sidebar.radio("Selecione o Desenvolvedor:", df["Desenvolvedor"].unique())

df_dev = df[df["Desenvolvedor"] == dev_selecionado]

total_linhas = df_dev["Linhas_Adicionadas"].sum()
st.metric(label=f"Total de Linhas Adicionadas por {dev_selecionado}", value=total_linhas)

st.subheader(f"Evolução Temporal de Bugs Gerados - {dev_selecionado}")
bugs_por_dia = df_dev.groupby("Data")["Bugs_Gerados"].sum().reset_index()
st.line_chart(data=bugs_por_dia, x="Data", y="Bugs_Gerados")

st.markdown("---")
if st.button("Descobrir Dev com Maior Média de Bugs por Commit"):
    media_bugs = df.groupby("Desenvolvedor")["Bugs_Gerados"].mean().reset_index()
    pior_dev = media_bugs.loc[media_bugs["Bugs_Gerados"].idxmax()]
    st.warning(f"Atenção: **{pior_dev['Desenvolvedor']}** possui a maior média de bugs por commit: **{pior_dev['Bugs_Gerados']:.2f}** bugs/commit.")
