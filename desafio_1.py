import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Rastreador de Bugs", layout="wide")
st.title("Desafio 1: O Rastreador de Bugs")

@st.cache_data
def get_data():
    return pd.DataFrame({
        'Bug_ID': [f'BUG-{i:03d}' for i in range(1, 16)],
        'Modulo': ['Backend', 'Frontend', 'DB'] * 5,
        'Severidade': ['Alta', 'Média', 'Baixa'] * 5,
        'Tempo_Resolucao_Horas': [12.5, -5.0, 3.2, np.nan, 8.5, 1.5, 4.0, 7.2, -1.0, 15.0, 2.5, 5.5, np.nan, 9.0, 6.0]
    })

df = get_data()

st.subheader("1. DataFrame Original")
st.dataframe(df)

df.loc[df['Tempo_Resolucao_Horas'] < 0, 'Tempo_Resolucao_Horas'] = np.nan
media_tempo = df['Tempo_Resolucao_Horas'].mean()
df['Tempo_Resolucao_Horas'] = df['Tempo_Resolucao_Horas'].fillna(media_tempo)

st.subheader("2. DataFrame após Limpeza de Dados")
st.markdown(f"Valores negativos e nulos substituídos pela média: **{media_tempo:.2f} horas**")
st.dataframe(df)

tempo_medio_por_modulo = df.groupby('Modulo')['Tempo_Resolucao_Horas'].mean().reset_index()
tempo_medio_por_modulo = tempo_medio_por_modulo.sort_values(by='Tempo_Resolucao_Horas', ascending=False)

st.subheader("3. Tempo Médio de Resolução por Módulo")
st.dataframe(tempo_medio_por_modulo)

st.subheader("4. Gráfico: Tempo de Resolução por Módulo")
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(tempo_medio_por_modulo['Modulo'], tempo_medio_por_modulo['Tempo_Resolucao_Horas'], color=['#e74c3c', '#f1c40f', '#2ecc71'])
ax.set_title('Tempo Médio de Resolução de Bugs por Módulo')
ax.set_xlabel('Módulo')
ax.set_ylabel('Tempo Médio (Horas)')
ax.grid(axis='y', linestyle='--', alpha=0.7)
st.pyplot(fig)
