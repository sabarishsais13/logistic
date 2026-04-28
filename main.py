import streamlit as st
import pandas as pd
import os

st.title("📦 Smart Logistics Tracker")

file = "data.csv"

# Load or create data
if os.path.exists(file):
    df = pd.read_csv(file)
else:
    df = pd.DataFrame(columns=["Order ID", "Customer", "Location", "Status"])

# Add new shipment
st.subheader("➕ Add Shipment")

order_id = st.text_input("Order ID")
customer = st.text_input("Customer Name")
location = st.text_input("Delivery Location")

if st.button("Add Shipment"):
    new_data = pd.DataFrame([[order_id, customer, location, "Pending"]],
                            columns=df.columns)
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(file, index=False)
    st.success("Shipment Added!")

# Update status
st.subheader("🔄 Update Status")

if not df.empty:
    selected_order = st.selectbox("Select Order", df["Order ID"])
    new_status = st.selectbox("New Status", ["Pending", "In Transit", "Delivered"])

    if st.button("Update"):
        df.loc[df["Order ID"] == selected_order, "Status"] = new_status
        df.to_csv(file, index=False)
        st.success("Status Updated!")

# View shipments
st.subheader("📋 All Shipments")

status_filter = st.selectbox("Filter", ["All", "Pending", "In Transit", "Delivered"])

if status_filter != "All":
    st.dataframe(df[df["Status"] == status_filter])
else:
    st.dataframe(df)