
import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(
    page_title="Gym Sales Dashboard",
    page_icon="💪",
    layout="wide"
)

st.title("💪 GymTech AI - Sales Dashboard")
st.caption("Daily Healthy Food Sales Management")

PRODUCTS = {
    "Sprouts Box": 30,
    "Protein Salad": 60,
    "Fruit Bowl": 50,
    "Peanut Butter Sandwich": 40,
}

CSV_FILE = "sales.csv"

# Load existing sales
if "sales" not in st.session_state:
    if os.path.exists(CSV_FILE):
        st.session_state.sales = pd.read_csv(CSV_FILE)
    else:
        st.session_state.sales = pd.DataFrame(
            columns=[
                "date", "product", "quantity",
                "unit_price", "revenue"
            ]
        )

# Sales input form
st.subheader("Add New Sale")

with st.form("sales_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        product = st.selectbox(
            "Select Product",
            list(PRODUCTS.keys())
        )

    with col2:
        quantity = st.number_input(
            "Quantity",
            min_value=1,
            value=1
        )

    with col3:
        sale_date = st.date_input(
            "Sale Date",
            value=date.today()
        )

    unit_price = PRODUCTS[product]
    st.write(f"Price per unit: ₹{unit_price}")

    submitted = st.form_submit_button("Add Sale")

    if submitted:
        revenue = quantity * unit_price

        new_sale = pd.DataFrame([{
            "date": str(sale_date),
            "product": product,
            "quantity": quantity,
            "unit_price": unit_price,
            "revenue": revenue
        }])

        st.session_state.sales = pd.concat(
            [st.session_state.sales, new_sale],
            ignore_index=True
        )

        st.session_state.sales.to_csv(
            CSV_FILE, index=False
        )

        st.success(
            f"Sale added! Revenue: ₹{revenue}"
        )

# Dashboard calculations
df = st.session_state.sales

total_revenue = (
    pd.to_numeric(df["revenue"]).sum()
    if not df.empty else 0
)

total_orders = len(df)

total_quantity = (
    pd.to_numeric(df["quantity"]).sum()
    if not df.empty else 0
)

# KPI metrics
st.divider()
st.subheader("Business Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Revenue", f"₹{total_revenue}")
col2.metric("Total Orders", total_orders)
col3.metric("Items Sold", total_quantity)

# Sales chart
st.divider()
st.subheader("Product-wise Revenue")

if not df.empty:
    chart_data = df.groupby("product")[
        "revenue"
    ].sum()

    st.bar_chart(chart_data)

    st.subheader("Sales History")
    st.dataframe(df, use_container_width=True)
else:
    st.info("No sales recorded yet.")
