import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

df_reviews = pd.read_csv('customer reviews.csv')
df_top100_books = pd.read_csv('Top-100 Trending Books.csv')

price_max = df_top100_books["book price"].max()
price_min = df_top100_books["book price"].min()

max_price = st.sidebar.slider("Price Range", price_min, price_max, price_max)
df_books = df_top100_books[df_top100_books["book price"] <= max_price]

st.dataframe(df_books)

# graficos
fig = px.bar(df_books["year of publication"].value_counts())
fig.update_layout(width=500, height=500)

fig2 = px.histogram(df_books["book price"])
fig2.update_layout(width=500, height=500)

col1, col2 = st.columns(2)
col1.plotly_chart(fig, use_container_width=False)
col2.plotly_chart(fig2, use_container_width=False)
