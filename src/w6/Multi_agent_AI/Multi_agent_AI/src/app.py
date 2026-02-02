import streamlit as st
from Multi_agent import research_agent, summarizer_agent, reporter_agent

st.set_page_config(page_title="Multi-Agent News Pipeline", layout="wide")

st.title("📰 Multi-Agent News Pipeline")
st.write("Demonstration of Agentic AI using Azure OpenAI")

topic = st.text_input("Enter News Topic", placeholder="e.g. India's AI Policy 2025")

if st.button("Generate News"):
    if topic:
        with st.spinner("Research Agent working..."):
            research = research_agent(topic)
            st.subheader("🔍 Research Agent Output")
            st.write(research)

        with st.spinner("Summarizer Agent working..."):
            summary = summarizer_agent(research)
            st.subheader("🧠 Summarizer Agent Output")
            st.write(summary)

        with st.spinner("Reporter Agent working..."):
            article = reporter_agent(summary)
            st.subheader("📝 Final News Article")
            st.write(article)
    else:
        st.warning("Please enter a topic")
