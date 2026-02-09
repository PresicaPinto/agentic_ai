🖼️ AI Image Analyzer 

An intelligent Image Analyzer application built with Python, Streamlit, and the Azure Vision REST API.
This project demonstrates key principles of modern AI development, including secure credential management, binary data handling, complex JSON parsing, and probabilistic decision-making based on AI-generated confidence scores.

✨ Core Features

Object Detection: Identifies objects in an image and displays them with numbered bounding boxes and a corresponding list.

AI-Generated Descriptions: Provides a human-readable description of the image content.

Intelligent Tagging: Generates descriptive tags and displays them as color-coded badges based on confidence levels:

🟢 High confidence

🟠 Medium confidence

⚪ Low confidence

Interactive Filtering: Sidebar slider to filter tags by confidence threshold, allowing users to manage uncertainty.

Text Recognition (OCR): Extracts and displays any printed text found within the image.

Secure Configuration: Loads Azure credentials securely from a .env file to avoid hardcoding sensitive information.

🛠️ Tech Stack

Backend: Python

Frontend: Streamlit

AI Service: Microsoft Azure Vision REST API

🚀 Getting Started
Prerequisites

Python 3.8 or higher

An Azure account with an AI Services or Computer Vision resource

Installation & Setup

Clone the repository:

git clone <your-repo-url>
cd <your-project-folder>/image_analyzer


Create a virtual environment (recommended):

python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate


Install dependencies:

pip install -r requirements.txt


Configure environment variables:

Create a .env file in the project root directory and add your Azure credentials:

AZURE_FOUNDRY_ENDPOINT="YOUR_AZURE_VISION_ENDPOINT"
AZURE_FOUNDRY_KEY="YOUR_AZURE_VISION_KEY"

▶️ Usage

1.  Run the Streamlit application:

    streamlit run app.py

2.  Open your browser and navigate to the local URL provided (e.g., `http://localhost:8501`).
3.  Upload an image using the sidebar and click "Analyze Image" to see the results.
