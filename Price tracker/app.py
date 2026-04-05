
import pandas as pd
import streamlit as st

df = pd.read_csv("books_data.csv")

st.title("📊 Product Price Tracker")

st.subheader("Dataset")
st.dataframe(df)

st.subheader("Filter by Rating")
rating = st.slider("Select Rating", 1, 5, 3)

filtered = df[df["Rating"] == rating]
st.write(filtered)

st.subheader("Price Distribution")
st.bar_chart(df["Price"])