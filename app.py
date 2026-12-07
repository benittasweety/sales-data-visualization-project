from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# -------------------- PAGE SETUP --------------------
st.set_page_config(page_title="Sales Visualization Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Data Analysis and Visualization Dashboard")
st.write("Explore sales, profit, products, categories, regions, and monthly trends.")

DATA_FILE = Path(__file__).parent / "data" / "sales_data.csv"

# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data(file_path):
    data = pd.read_csv(file_path)
    required_columns = [
        "Order_ID", "Date", "Product", "Category", "Region",
        "Quantity", "Unit_Price", "Revenue", "Cost", "Profit"
    ]
    missing = [column for column in required_columns if column not in data.columns]
    if missing:
        raise ValueError(f"CSV is missing required columns: {missing}")
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    for column in ["Quantity", "Unit_Price", "Revenue", "Cost", "Profit"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")
    data = data.dropna(subset=["Date", "Product", "Revenue", "Profit"])
    return data

try:
    df = load_data(DATA_FILE)
except Exception as error:
    st.error(f"Could not load the dataset: {error}")
    st.stop()

# -------------------- SIDEBAR FILTERS --------------------
st.sidebar.header("Filter the data")
regions = st.sidebar.multiselect("Select region", sorted(df["Region"].dropna().unique()),
                                 default=sorted(df["Region"].dropna().unique()))
categories = st.sidebar.multiselect("Select category", sorted(df["Category"].dropna().unique()),
                                    default=sorted(df["Category"].dropna().unique()))

filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()

if filtered.empty:
    st.warning("No records match these filters. Select at least one region and category.")
    st.stop()

# -------------------- KPI METRICS --------------------
total_revenue = filtered["Revenue"].sum()
total_profit = filtered["Profit"].sum()
total_orders = filtered["Order_ID"].nunique()
total_units = filtered["Quantity"].sum()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
c2.metric("Total Profit", f"₹{total_profit:,.0f}")
c3.metric("Total Orders", f"{total_orders:,}")
c4.metric("Units Sold", f"{total_units:,}")

st.divider()

# -------------------- MONTHLY SALES LINE CHART --------------------
st.subheader("1. Monthly Sales Trend")
monthly = (filtered.set_index("Date").resample("MS")["Revenue"].sum().reset_index())
fig1, ax1 = plt.subplots(figsize=(10, 4))
sns.lineplot(data=monthly, x="Date", y="Revenue", marker="o", ax=ax1)
ax1.set_title("Monthly Revenue")
ax1.set_xlabel("Month")
ax1.set_ylabel("Revenue (₹)")
ax1.tick_params(axis="x", rotation=35)
fig1.tight_layout()
st.pyplot(fig1)
plt.close(fig1)

# -------------------- PRODUCT BAR CHART --------------------
left, right = st.columns(2)
with left:
    st.subheader("2. Revenue by Product")
    product_sales = (filtered.groupby("Product", as_index=False)["Revenue"]
                     .sum().sort_values("Revenue", ascending=False))
    fig2, ax2 = plt.subplots(figsize=(7, 4))
    sns.barplot(data=product_sales, x="Revenue", y="Product", ax=ax2)
    ax2.set_title("Revenue by Product")
    ax2.set_xlabel("Revenue (₹)")
    ax2.set_ylabel("Product")
    fig2.tight_layout()
    st.pyplot(fig2)
    plt.close(fig2)

# -------------------- CATEGORY PIE CHART --------------------
with right:
    st.subheader("3. Sales Share by Category")
    category_sales = filtered.groupby("Category")["Revenue"].sum()
    fig3, ax3 = plt.subplots(figsize=(7, 4))
    ax3.pie(category_sales, labels=category_sales.index, autopct="%1.1f%%", startangle=90)
    ax3.set_title("Revenue Share by Category")
    ax3.axis("equal")
    fig3.tight_layout()
    st.pyplot(fig3)
    plt.close(fig3)

# -------------------- REGION PROFIT CHART --------------------
st.subheader("4. Profit by Region")
region_profit = filtered.groupby("Region", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
fig4, ax4 = plt.subplots(figsize=(9, 4))
sns.barplot(data=region_profit, x="Region", y="Profit", ax=ax4)
ax4.set_title("Profit by Region")
ax4.set_xlabel("Region")
ax4.set_ylabel("Profit (₹)")
fig4.tight_layout()
st.pyplot(fig4)
plt.close(fig4)

# -------------------- DATA STORY / INSIGHTS --------------------
st.subheader("5. Business Insights")
best_product = product_sales.iloc[0]
best_region = region_profit.iloc[0]
best_month = monthly.loc[monthly["Revenue"].idxmax()] if not monthly.empty else None

i1, i2, i3 = st.columns(3)
i1.info(f"**Top product by revenue:** {best_product['Product']} (₹{best_product['Revenue']:,.0f})")
i2.info(f"**Most profitable region:** {best_region['Region']} (₹{best_region['Profit']:,.0f})")
if best_month is not None:
    i3.info(f"**Best sales month:** {best_month['Date']:%B %Y} (₹{best_month['Revenue']:,.0f})")

st.subheader("6. Filtered Sales Data")
st.dataframe(filtered, use_container_width=True)

csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data as CSV", data=csv_bytes,
                   file_name="filtered_sales_data.csv", mime="text/csv")

st.caption("Project demo dataset. Replace data/sales_data.csv with your own data using the same column names.")
