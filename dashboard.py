import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# Configuração da página web
st.set_page_config(page_title="Dashboard Olist", layout="wide")

st.title("📊 Dashboard de Vendas - E-commerce Olist")
st.markdown("Consumindo dados da **Camada Ouro** do Data Warehouse em PostgreSQL.")
st.divider() # Uma linha para separar visualmente

@st.cache_data
def carregar_dados():
    engine = create_engine('postgresql://admin:password123@localhost:5432/dw_portfolio')
    query = """
    SELECT 
        f.data_compra,
        f.valor_total,
        f.status_pedido,
        p.categoria_produto,
        c.estado
    FROM analytics.fato_vendas f
    LEFT JOIN analytics.dim_produtos p ON f.id_produto = p.id_produto
    LEFT JOIN analytics.dim_clientes c ON f.id_cliente = c.id_cliente
    WHERE f.status_pedido = 'delivered' -- Pegando só pedidos entregues!
    """
    df = pd.read_sql(query, engine)
    return df

df = carregar_dados()

# --- SEÇÃO 1: INDICADORES PRINCIPAIS (KPIs) ---
st.subheader("Indicadores Gerais")
col1, col2, col3 = st.columns(3)

faturamento_total = df['valor_total'].sum()
total_pedidos = len(df)
ticket_medio = faturamento_total / total_pedidos

with col1:
    st.metric("Faturamento Total", f"R$ {faturamento_total:,.2f}".replace(',', '_').replace('.', ',').replace('_', '.'))
with col2:
    st.metric("Total de Pedidos Entregues", f"{total_pedidos:,}".replace(',', '.'))
with col3:
    st.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}".replace(',', '_').replace('.', ',').replace('_', '.'))

st.divider()

# --- SEÇÃO 2: GRÁFICOS ---
col_grafico1, col_grafico2 = st.columns(2)

with col_grafico1:
    st.subheader("Faturamento por Estado")
    # Agrupando os dados por estado e somando o valor
    vendas_estado = df.groupby('estado')['valor_total'].sum().sort_values(ascending=False).head(10)
    st.bar_chart(vendas_estado)

with col_grafico2:
    st.subheader("Top 10 Categorias Mais Vendidas")
    # Agrupando por categoria
    vendas_categoria = df.groupby('categoria_produto')['valor_total'].sum().sort_values(ascending=False).head(10)
    st.bar_chart(vendas_categoria)

# Opcional: Se quiser ver a tabela, deixamos ela escondida num botão expansível para não poluir
with st.expander("Ver dados brutos da tabela"):
    st.dataframe(df.head(100))