import streamlit as st
from chatbot_with_memory import generate_response

st.set_page_config(page_title="Customer Support Bot", layout="centered")

st.title("📞 Customer Support Bot with Memory")

customer_id = st.text_input("Customer ID",placeholder="Enter Customer ID")
product = st.text_input("Product / Service")
issue_type = st.selectbox("Issue Type", ["Billing", "Technical", "Delivery"])
query = st.text_area("Customer Query")

if st.button("Generate Response"):
    if query and product:
        response = generate_response(
            customer_id,
            query,
            product,
            issue_type
        )
        st.subheader("🤖 Support Response")
        st.success(response)
    else:
        st.warning("Please fill all fields")

st.info("📜 Use the **History** page from the sidebar to view past conversations.")
