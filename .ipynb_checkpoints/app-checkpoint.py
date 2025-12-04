import streamlit as st
import pandas as pd
import plotly.express as px

# Load Data
df = pd.read_csv("shopping_trends.csv")

# App Theme Configuration
st.set_page_config(page_title="Shopping Dashboard", layout="wide")

# Sidebar Navigation
st.sidebar.title("📊 Sidebar")
menu = st.sidebar.radio("Navigation", ["Home", "Products", "Locations"])

# Home Page
if menu == "Home":
    st.title("🏠 Home Dashboard")
    st.write("Welcome to the Shopping Trends Dashboard!")
    st.image("https://cdn-icons-png.flaticon.com/512/3595/3595455.png", width=200)

# Products Page
elif menu == "Products":
    st.title("Products 📈")

    # KPI Metrics
    total_sales = df["Purchase Amount (USD)"].sum()
    unique_categories = df["Category"].nunique()
    unique_products = df["Item Purchased"].nunique()

    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Total Sales", f"{total_sales:,.0f}")
    col2.metric("📦 Categories", unique_categories)
    col3.metric("🛍 Products", unique_products)

    st.sidebar.subheader("Select The Category")
    categories = st.sidebar.multiselect(
        " ",
        df["Category"].unique(),
        default=df["Category"].unique()
    )

    st.sidebar.subheader("Select The Size")
    sizes = st.sidebar.multiselect(
        " ",
        df["Size"].unique(),
        default=df["Size"].unique()
    )

    st.sidebar.subheader("Select The Location")
    selected_location = st.sidebar.selectbox(
        " ",
        ["ALL"] + list(df["Location"].unique())
    )

    # Filter data
    filtered_df = df[df["Category"].isin(categories) & df["Size"].isin(sizes)]
    if selected_location != "ALL":
        filtered_df = filtered_df[filtered_df["Location"] == selected_location]

    # Top 10 Products Bar Chart
    product_count = (
        filtered_df["Item Purchased"]
        .value_counts()
        .head(10)
        .reset_index()
    )
    product_count.columns = ["Product", "Frequency"]

    fig_bar = px.bar(
        product_count,
        x="Product",
        y="Frequency",
        text="Frequency",
        title="Top 10 Products",
    )
    fig_bar.update_traces(textposition="outside")

    # Pie Chart (Size Popularity)
    size_count = filtered_df["Size"].value_counts().reset_index()
    size_count.columns = ["Size", "Count"]

    fig_pie = px.pie(
        size_count,
        names="Size",
        values="Count",
        title="The Popularity of Size",
        hole=0.3
    )

    col1, col2 = st.columns(2)
    col1.plotly_chart(fig_bar, use_container_width=True)
    col2.plotly_chart(fig_pie, use_container_width=True)

# Locations Page
elif menu == "Locations":
    st.title("📍 Locations")

    location_count = df["Location"].value_counts().reset_index()
    location_count.columns = ["Location", "Customers"]

    fig_location = px.bar(
        location_count,
        x="Location",
        y="Customers",
        title="Customers by Location",
        text="Customers",
    )
    fig_location.update_traces(textposition="outside")

    st.plotly_chart(fig_location, use_container_width=True)
