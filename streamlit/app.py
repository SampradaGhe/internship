import streamlit as st
import pandas as pd
import plotly.express as px

# Page Settings
st.set_page_config(page_title="Products Dashboard", layout="wide", page_icon="🛍️")

# Theme Styling Dark Mode (Optional)
st.markdown("""
    <style>
        .stApp { background-color: #0e1117; }
        h1, h2, h3, h4, h5 { color: white; }
    </style>
""", unsafe_allow_html=True)

# Load Data
df = pd.read_csv("shopping_trends.csv")

# Sidebar Navigation
menu = st.sidebar.radio("Sidebar", ["Home", "Products", "Locations"])

if menu == "Home":
    st.title("🏠 Home")
    st.write("Welcome to Shopping Trends Dashboard!")

elif menu == "Products":
    st.title("Products 📊")

    # Sidebar Filters
    st.sidebar.subheader("Filters")

    category_options = st.sidebar.multiselect("Select The Category 🛍️", df["Category"].unique())
    size_options = st.sidebar.multiselect("Select The Size 📏", df["Size"].unique())
    location_options = st.sidebar.selectbox("Select The Location 📍", ["ALL"] + list(df["Location"].unique()))

    # Filtering
    filtered_df = df.copy()

    if category_options:
        filtered_df = filtered_df[filtered_df["Category"].isin(category_options)]

    if size_options:
        filtered_df = filtered_df[filtered_df["Size"].isin(size_options)]

    if location_options != "ALL":
        filtered_df = filtered_df[filtered_df["Location"] == location_options]

    # KPI Boxes
    total_sales = filtered_df["Purchase Amount (USD)"].sum()
    total_categories = filtered_df["Category"].nunique()
    total_products = filtered_df["Item Purchased"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("💵 Total Sales", f"{total_sales:,.0f}")
    col2.metric("📦 Categories", total_categories)
    col3.metric("🛒 Products", total_products)

    # Top 10 Products Chart
    st.subheader("Top 10 Products")
    product_count = filtered_df["Item Purchased"].value_counts().head(10)

    fig_bar = px.bar(
        product_count,
        x=product_count.index,
        y=product_count.values,
        text=product_count.values,
        labels={"x": "Product", "y": "Popularity (%)"},
    )
    fig_bar.update_traces(marker_color="#ff006f", textposition="outside")
    st.plotly_chart(fig_bar, use_container_width=True)

    # Popularity of Size Pie Chart
    st.subheader("The Popularity of Size")
    size_count = filtered_df["Size"].value_counts()

    fig_pie = px.pie(size_count, names=size_count.index, values=size_count.values,
                     hole=0.3)
    st.plotly_chart(fig_pie, use_container_width=True)

elif menu == "Locations":
    st.title("🌍 Locations")
    st.write("Location insights coming soon...")
