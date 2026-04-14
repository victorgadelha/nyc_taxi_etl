import streamlit as st
import pandas as pd

st.set_page_config(page_title="NYC Taxi BI", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_parquet('data/taxis_processados.parquet')
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['hora'] = df['tpep_pickup_datetime'].dt.hour
    df['dia_semana'] = df['tpep_pickup_datetime'].dt.day_name()
    return df

df = load_data()

st.title("🚖 NYC Taxi - Painel de Inteligência")

# --- MENU DE TABS ---
tab_exec, tab_oper, tab_fin, tab_anom, tab_geo = st.tabs([
    "📊 Executiva", "⚙️ Operacional", "💰 Financeira", "⚠️ Anomalias", "🗺️ Geográfica"
])

# 1. VIEW EXECUTIVA
with tab_exec:
    st.header("Indicadores Chave (KPIs)")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Receita Total", f"$ {df['total_amount'].sum()/1e6:.2f}M")
    c2.metric("Total de Corridas", f"{len(df):,}")
    c3.metric("Ticket Médio", f"$ {df['total_amount'].mean():.2f}")
    c4.metric("Score Qualidade", "98.2%", "+0.5%") # Exemplo simulado
    
    st.divider()
    st.subheader("Tendência de Faturamento por Hora")
    receita_hora = df.groupby('hora')['total_amount'].sum()
    st.area_chart(receita_hora)

# 2. VIEW OPERACIONAL POR HORA
with tab_oper:
    st.header("Métricas Operacionais Detalhadas")
    resumo_op = df.groupby('hora').agg({
        'total_amount': 'count',
        'fare_amount': 'mean',
        'trip_duration_min': 'mean',
        'velocidade_mph': 'mean'
    }).rename(columns={'total_amount': 'Volume'})
    
    st.line_chart(resumo_op[['trip_duration_min', 'velocidade_mph']])
    st.dataframe(resumo_op, use_container_width=True)

# 3. VIEW FINANCEIRA
with tab_fin:
    st.header("Análise Financeira e Meios de Pagamento")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        st.subheader("Participação por Pagamento")
        st.bar_chart(df['payment_type'].value_counts())
    with col_f2:
        st.subheader("Gorjeta Média por Turno")
        st.bar_chart(df.groupby('day_shift', observed=True)['tip_amount'].mean())

# 4. VIEW DE ANOMALIAS
with tab_anom:
    st.header("Investigação de Corridas Suspeitas")
    st.info("Filtro automático de viagens com velocidade > 80mph ou durações extremas.")
    anomalias = df[(df['velocidade_mph'] > 80) | (df['trip_duration_min'] > 120)]
    st.dataframe(anomalias, use_container_width=True)

# 5. VIEW GEOGRÁFICA (Top Zonas)
with tab_geo:
    st.header("Zonas de Maior Movimento (Pickup)")
    top_zones = df['PULocationID'].value_counts().head(10)
    st.bar_chart(top_zones)