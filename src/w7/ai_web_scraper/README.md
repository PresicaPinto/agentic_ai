# AI Web Scraper & Summarizer

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-red.svg)](https://streamlit.io)
[![pydantic](https://img.shields.io/badge/pydantic-2.0%2B-orange.svg)](https://pydantic.dev/)

An enterprise-style web scraping and summarization tool that extracts the main content from a URL and uses Azure
OpenAI to generate a structured, high-quality summary. This project emphasizes production-level reliability through
robust error handling and strict data validation.

## Key Features

- **Graceful Error Handling**: Intelligently handles common web scraping issues like HTTP errors (e.g., 403
  Forbidden), timeouts, and invalid URLs without crashing.
- **Structured & Validated AI Output**: Uses Pydantic to enforce a strict schema for the AI's output, guaranteeing
  data integrity and consistency before it's saved or displayed.
- **Interactive & Responsive UI**: Built with Streamlit, the UI provides a polished user experience with real-time
  progress bars, status updates, and disabled buttons during processing.
- **Clean Content Extraction**: Implements heuristics to separate the main article text from boilerplate content
  like navbars, footers, and ads.
- **Database Caching**: Automatically saves successful summaries to a local SQLite database to prevent
  re-processing the same URL, saving time and API costs.
- **Professional Readme & Setup**: Includes a `.env.example` and clear setup instructions for easy project
  replication.

## Technologies Used

- **Backend**: Python
- **Frontend**: Streamlit
- **AI Model**: Azure OpenAI (GPT series)
- **Data Validation**: Pydantic
- **Web Scraping**: Requests, BeautifulSoup4
- **Database**: SQLite

## Setup & Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/PresicaPinto/agentic_ai.git
   cd agentic_ai/src/w7/ai_web_scraper
