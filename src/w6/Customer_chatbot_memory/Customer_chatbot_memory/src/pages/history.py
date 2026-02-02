import streamlit as st
from chatbot_with_memory import get_customer_history, get_all_customer_ids

st.set_page_config(page_title="Conversation History")

st.title("📜 Conversation History")

customer_ids = get_all_customer_ids()

# Case 1: No chats in system at all
if not customer_ids:
    st.info("No chats available.")
else:
    selected_customer = st.selectbox(
        "Select Customer ID",
        customer_ids
    )

    history = get_customer_history(selected_customer)

    # Case 2: Selected customer has no chats
    if not history:
        st.info("No chats available.")
    else:
        for i, h in enumerate(history, 1):
            with st.expander(f"Issue {i} • {h['issue_type']}"):
                st.markdown(f"""
                **Customer Issue:**  
                {h['issue']}

                **Bot Response:**  
                {h['response']}
                """)
