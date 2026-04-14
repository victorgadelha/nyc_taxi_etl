import streamlit as st
import pandas as pd

st.set_page_config(page_title="NYC Taxi Analytics", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_parquet('data/taxis_processados.parquet')
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['hora'] = df['tpep_pickup_datetime'].dt.hour
    df['dia_semana'] = df['tpep_pickup_datetime'].dt.day_name()
    return df

df = load_data()

st.title("🚕 Sistema de Visualização - NYC Taxi")

tab1, tab2, tab3, tab4 = st.tabs([
    "⏰ Por Hora", 
    "🏢 Por Fornecedor", 
    "💳 Por Pagamento", 
    "📅 Dia da Semana"
])

with tab1:
    st.header("Picos de Demanda e Preços")
    resumo_hora = df.groupby('hora').agg(
        total_corridas=('total_amount', 'count'),
        preco_medio=('total_amount', 'mean')
    ).reset_index()
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Volume de Corridas")
        st.bar_chart(resumo_hora, x='hora', y='total_corridas')
    with col2:
        st.subheader("Variação de Preço Médio")
        st.line_chart(resumo_hora, x='hora', y='preco_medio')

with tab2:
    st.header("Desempenho por Fornecedor")
    resumo_vendor = df.groupby('VendorID').agg(
        volume=('total_amount', 'count'),
        receita_total=('total_amount', 'sum'),
        ticket_medio=('total_amount', 'mean')
    ).reset_index()
    st.dataframe(resumo_vendor, use_container_width=True)

with tab3:
    st.header("Comportamento de Pagamento e Gorjetas")
    resumo_pagto = df.groupby('payment_type').agg(
        participacao=('total_amount', 'count'),
        gorjeta_media=('tip_amount', 'mean')
    ).reset_index()
    
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Participação das Formas de Pagamento")
        st.bar_chart(resumo_pagto, x='payment_type', y='participacao')
    with c2:
        st.subheader("Média de Gorjeta por Tipo")
        st.bar_chart(resumo_pagto, x='payment_type', y='gorjeta_media')

with tab4:
    st.header("Padrões Semanais de Uso")
    resumo_semana = df.groupby('dia_semana').agg(
        contagem=('total_amount', 'count')
    ).reset_index()
    st.bar_chart(resumo_semana, x='dia_semana', y='contagem')