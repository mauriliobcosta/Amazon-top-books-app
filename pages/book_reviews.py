import streamlit as st
import pandas as pd

st.set_page_config(layout="wide", page_title="Book Reviews", page_icon="📚")

df_reviews = pd.read_csv('customer reviews.csv')
df_top100_books = pd.read_csv('Top-100 Trending Books.csv')

# BARRA LATERAL SELECAO DE LIVROS
books = df_top100_books["book title"].unique()
book = st.sidebar.selectbox("Books", books)

# REVIEWS STREAMLIT
df_books = df_top100_books[df_top100_books["book title"] == book]
df_reviews_filtrado = df_reviews[df_reviews["book name"] == book]

book_title = df_books["book title"].iloc[0]
book_genre = df_books["genre"].iloc[0]
book_price = f"${df_books['book price'].iloc[0]}"
book_rating = df_books["rating"].iloc[0]
book_year = df_books["year of publication"].iloc[0]
book_author = df_books["author"].iloc[0]
book_url = df_books["url"].iloc[0]

# CABEÇALHO
st.title(book_title)
st.subheader(f"Book written by: {book_author}")
st.markdown(f"**Genre:** {book_genre}")

if pd.notna(book_url):
    st.link_button("🛒 Get the book", book_url)

st.divider()

# MÉTRICAS
col1, col2, col3 = st.columns(3)
col1.metric("💰 Price", book_price)
col2.metric("⭐ Rating", book_rating)
col3.metric("📅 Publication Year", book_year)

st.divider()

# AVALIAÇÕES
st.header("Customer reviews 💬")

if len(df_reviews_filtrado) == 0:
    st.info("There are no customer reviews for this book yet.")
else:
    for row in df_reviews_filtrado.values:
        message = st.chat_message(str(row[3]))
        message.write(f"**{row[2]}** ({row[4]} ⭐)")
        message.write(row[5])
