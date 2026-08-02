import streamlit as st
import pandas as pd

# -------------------------
# Page Configuration
# -------------------------
st.set_page_config(
    page_title="Retail Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------
# Load Data
# -------------------------
df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])
df["Sales"] = df["Quantity"] * df["Price"]

# -------------------------
# Sidebar
# -------------------------
st.sidebar.title("📌 Filters")

region = st.sidebar.selectbox(
    "Region",
    ["All"] + sorted(df["Region"].unique().tolist())
)

category = st.sidebar.selectbox(
    "Category",
    ["All"] + sorted(df["Category"].unique().tolist())
)

product = st.sidebar.selectbox(
    "Product",
    ["All"] + sorted(df["Product"].unique().tolist())
)

search = st.sidebar.text_input("🔍 Search Product")

# Date Filter
min_date = df["Date"].min()
max_date = df["Date"].max()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_df = df.copy()

if region != "All":
    filtered_df = filtered_df[
        filtered_df["Region"] == region
    ]

if category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == category
    ]

if product != "All":
    filtered_df = filtered_df[
        filtered_df["Product"] == product
    ]

if search:
    filtered_df = filtered_df[
        filtered_df["Product"]
        .str.contains(search, case=False)
    ]

if len(date_range) == 2:
    start, end = pd.to_datetime(date_range)
    filtered_df = filtered_df[
        (filtered_df["Date"] >= start)
        &
        (filtered_df["Date"] <= end)
    ]
st.sidebar.markdown("---")

st.sidebar.info(
"""
### 📊 Dashboard Info

👩‍💻 Developer:
**Vasupilli Yagnasri**

🛠 Built with

• Python

• Pandas

• Streamlit
"""
)
# -------------------------
# Title
# -------------------------
st.title("📊 Retail Sales Analytics Dashboard")
st.markdown("### Analyze Sales Performance with Python & Streamlit")
st.success("🚀 Interactive dashboard built using Python, Pandas & Streamlit")
# -------------------------
# KPIs
# -------------------------
total_sales = filtered_df["Sales"].sum()
total_orders = len(filtered_df)
avg_order = filtered_df["Sales"].mean()

best_product = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .idxmax()
    if not filtered_df.empty
    else "-"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Revenue",
    f"₹{total_sales:,.0f}"
)

col2.metric(
    "📦 Orders",
    total_orders
)

col3.metric(
    "📈 Avg Order",
    f"₹{avg_order:,.0f}" if total_orders else "₹0"
)

col4.metric(
    "🏆 Best Product",
    best_product
)
st.divider()

st.subheader("📌 Dataset Summary")

c1, c2, c3 = st.columns(3)

c1.info(
f"📅 Date Range\n\n{df['Date'].min().date()} ➜ {df['Date'].max().date()}"
)

c2.info(
f"📦 Products\n\n{df['Product'].nunique()}"
)

c3.info(
f"🌍 Regions\n\n{df['Region'].nunique()}"
)
# -------------------------
# Divider
# -------------------------
st.divider()

# -------------------------
# Charts
# -------------------------
left, right = st.columns(2)

with left:
    st.subheader("📦 Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(
        category_sales,
        use_container_width=True
    )

with right:
    st.subheader("🌍 Sales by Region")

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(region_sales)

# -------------------------
# Monthly Sales Trend
# -------------------------
st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df
    .set_index("Date")
    .resample("ME")["Sales"]
    .sum()
)

st.line_chart(monthly_sales)

# -------------------------
# Top Products
# -------------------------
st.subheader("🏆 Top 10 Products")

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.dataframe(
    top_products.reset_index(),
    use_container_width=True
)

# -------------------------
# Sales Data
# -------------------------
st.subheader("📋 Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# -------------------------
# Download Button
# -------------------------
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="filtered_sales.csv",
    mime="text/csv"
)

# -------------------------
# Business Insights
# -------------------------
st.subheader("💡 Business Insights")

col1, col2 = st.columns(2)

highest_region = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .idxmax()
)

highest_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

best_product = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .idxmax()
)

highest_sales = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .max()
)

with col1:
    st.success(f"🌍 Highest Revenue Region: {highest_region}")
    st.success(f"📦 Best Category: {highest_category}")

with col2:
    st.success(f"🏆 Best Product: {best_product}")
    st.success(f"💰 Product Revenue: ₹{highest_sales:,.0f}")

if not filtered_df.empty:

    top_region = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .idxmax()
    )

    top_category = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .idxmax()
    )

    st.success(f"🌍 Highest Revenue Region: **{top_region}**")
    st.success(f"📦 Best Performing Category: **{top_category}**")

else:
    st.warning("No data available for the selected filters.")

st.markdown("---")
st.caption("Built with ❤️ using Python, Pandas & Streamlit")
st.markdown("---")

st.markdown("""
<div style="text-align:center">

## 📊 Retail Sales Analytics Dashboard

Built with ❤️ using Python • Pandas • Streamlit

👩‍💻 Developed by **Vasupilli Yagnasri**

</div>
""", unsafe_allow_html=True)