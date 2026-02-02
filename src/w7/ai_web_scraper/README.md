# AI Web Scraper & Summarizer

This project fetches content from URLs or emails, cleans the text, and uses Azure OpenAI to generate concise summaries.
It outputs structured JSON and displays results in a Streamlit interface.

## System Architecture

![System Design](system_design.png)

This diagram shows the flow of the AI Web Scraper & Summarizer:
User → Streamlit UI → Fetch Agent → Clean & Validate → Azure OpenAI → JSON Output


**Features**
- Input URL or paste email text
- Web scraping and text cleaning
- AI-powered summarization (bullets + short paragraph)
- JSON structured output
- Error handling for network/parsing failures
- Optional: save summaries locally or in database

**Tech Stack**
- Python, Streamlit
- Requests, BeautifulSoup4
- Azure OpenAI API
- JSON for structured output
- Optional: SQLite/PostgreSQL, Pinecone

**How to Run**
1. Clone the repository
2. Install dependencies: pip install -r requirements.txt
3. Set Azure OpenAI API key
4. Run Streamlit: streamlit run app.py
