import streamlit as st 
import pandas as pd
import plotly.express as px 

st.set_page_config(layout="wide")


# Com uma visão mensão 

# Faturamento por unidade 

# Tipo de produto mais vendido , contribuição por filial,

# Desempenho das formas de pagamento

# Como estão as avaliações das filiais

df = pd.read_csv("supermarket_sales.csv" , sep=";" , decimal=",")
df["Date"] = pd.to_datetime(df["Date"])
 # Data dentro do Dataframe estava dando Object , acabei realizando a conversão em formato de data
df = df.sort_values("Date") # Estou ordenando pelo df date


# Tecnica para ver quantos meses e ano 

df["Month"] = df["Date"].apply(lambda x: str(x.year) + "-" + str(x.month)) # Apliquei uma função lambda _> Função de uma linha só . para pegar o meu X que é cada linha do meu Date e pego meu ano agrupo 
month = st.sidebar.selectbox("Mês" ,df["Month"].unique() )  # Aqui estou preenchendo na sidebar dele . E trago os valores da select box que vai ser os valores que eu encontrar no month . Ele me devolve uma lista com 3 valores que ele so encontrou 6 meses nesse conjunto de dados

df_filtered = df[df["Month"] == month] # Faço o filtro do pandas


col1,col2 = st.columns(2) # Aqui ele vai preenchendo da medida que ele vai encontrando . Pedi que ele criasse duas caixas imaginárias 
col3, col4 , col5 = st.columns(3)

fig_date = px.bar(df_filtered, x="Date", y="Total", color="City" ,title="Faturamento por dia")   # Gráfico que vai mostrar o faturamento por dia filtrado
col1.plotly_chart(fig_date, use_container_width=True)

fig_prod = px.bar(   # Meu segundo dashboard de faturamento 
    df_filtered,
    x="Date",
    y="Product line",  
    color="City",
    title="Faturamento por tipo de produto",
    orientation="h"
)
col2.plotly_chart(fig_prod, use_container_width=True)


city_total = df_filtered.groupby("City")[["Total"]].sum().reset_index() # Tipo de produto mais vendido , contribuição por filial
fig_city = px.bar(city_total, x="City", y="Total",  title="Faturamento por filial")   # Gráfico que vai mostrar o faturamento por dia filtrado
col3.plotly_chart(fig_city, use_container_width=True)

fig_kind = px.pie(df_filtered, values="Total", names="Payment",  title="Faturamento por tipo de pagamento")   # Gráfico que vai mostrar o faturamento por dia filtrado
col4.plotly_chart(fig_kind, use_container_width=True)


city_total = df_filtered.groupby("City")[["Rating"]].mean().reset_index()
fig_rating = px.bar(df_filtered, y="Rating", x="City",
title="Avaliação")
col5.plotly_chart(fig_rating , use_container_width=True)