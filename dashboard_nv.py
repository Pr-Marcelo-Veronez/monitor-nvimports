import streamlit as st
import pandas as pd

st.set_page_config(page_title="NV Imports - Dashboard", layout="wide")

st.title("🧢 NV Imports — Dashboard de Vendas e Lucro")

# Carregar dados
@st.cache_data
def load_data(path="dados_vendas.xlsx"):
    df = pd.read_excel(path)
    return df

df = load_data()

# Mostrar dados e filtros
st.sidebar.header("Filtros")
meses = df["Mês"].unique().tolist()
mes_selecionado = st.sidebar.selectbox("Mês", ["Todos"] + meses, index=0)

categorias = df["Categoria"].unique().tolist()
categoria_selecionada = st.sidebar.multiselect("Categoria", ["Todas"] + categorias, default=["Todas"])

df_filtrado = df.copy()
if mes_selecionado != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Mês"] == mes_selecionado]

if "Todas" not in categoria_selecionada:
    df_filtrado = df_filtrado[df_filtrado["Categoria"].isin(categoria_selecionada)]

# Cálculos de faturamento e lucro
df_filtrado["Faturamento"] = df_filtrado["Preço"] * df_filtrado["Vendas"]
df_filtrado["CustoTotal"] = df_filtrado["Custo"] * df_filtrado["Vendas"]
df_filtrado["LucroTotal"] = df_filtrado["Faturamento"] - df_filtrado["CustoTotal"]
df_filtrado["Margem (%)"] = (df_filtrado["LucroTotal"] / df_filtrado["Faturamento"]).fillna(0) * 100

# Métricas principais
total_vendas = df_filtrado["Vendas"].sum()
total_faturamento = df_filtrado["Faturamento"].sum()
total_lucro = df_filtrado["LucroTotal"].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Unidades vendidas", f"{int(total_vendas)}")
col2.metric("Faturamento (R$)", f"{total_faturamento:,.2f}")
col3.metric("Lucro (R$)", f"{total_lucro:,.2f}")

st.markdown("---")
st.subheader("📋 Tabela de produtos (filtrada)")
st.dataframe(df_filtrado[["Produto","Categoria","Preço","Custo","Vendas","Faturamento","LucroTotal","Margem (%)"]].rename(columns={"LucroTotal":"Lucro R$"}))

st.subheader("📈 Vendas por produto")
st.bar_chart(df_filtrado.set_index("Produto")["Vendas"])

st.subheader("💰 Faturamento por categoria")
st.bar_chart(df_filtrado.groupby("Categoria")["Faturamento"].sum())

st.subheader("📊 Margem média por categoria")
margem_cat = df_filtrado.groupby("Categoria")["Margem (%)"].mean()
st.bar_chart(margem_cat)

st.markdown("---")
st.write("🔁 Para atualizar os dados, substitua o arquivo `dados_vendas.xlsx` e recarregue a página.")
