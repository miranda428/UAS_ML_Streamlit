import streamlit as st
import pandas as pd

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("C:/Users/LENOV/aku/Books.csv", low_memory=False)
    return df

df = load_data()

st.title("📚 Book Explorer App")

# Sidebar Filters
st.sidebar.header("🔍 Filter Buku")
author = st.sidebar.selectbox("Pilih Penulis", ['Semua'] + sorted(df['Book-Author'].dropna().unique().tolist()))
year = st.sidebar.selectbox("Pilih Tahun Terbit", ['Semua'] + sorted(df['Year-Of-Publication'].dropna().astype(str).unique().tolist()))

# Filter berdasarkan input
filtered_df = df.copy()
if author != 'Semua':
    filtered_df = filtered_df[filtered_df['Book-Author'] == author]
if year != 'Semua':
    filtered_df = filtered_df[filtered_df['Year-Of-Publication'].astype(str) == year]

# Search
search = st.text_input("🔎 Cari Judul Buku")
if search:
    filtered_df = filtered_df[filtered_df['Book-Title'].str.contains(search, case=False, na=False)]

# Display data
st.markdown(f"### Menampilkan {len(filtered_df)} buku")
for _, row in filtered_df.iterrows():
    st.image(row['Image-URL-M'], width=100)
    st.write(f"**{row['Book-Title']}**")
    st.write(f"✍️ {row['Book-Author']} | 🏢 {row['Publisher']} | 📅 {row['Year-Of-Publication']}")
    st.markdown("---")
