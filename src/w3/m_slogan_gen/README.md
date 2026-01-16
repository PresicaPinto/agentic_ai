 # Marketing Slogan Generator

  A prompt library and marketing slogan generator that uses Azure OpenAI to create catchy marketing slogans for different products.

  ## Features

  - 3 reusable prompt templates (General, Bold, Friendly)
  - Flexible variable insertion (product name, target audience, tone)
  - Azure OpenAI API integration
  - Support for multiple products

  ## Installation

  1. Install Python dependencies:

  ```bash
  pip install -r requirements.txt

  2. Set up your Azure OpenAI credentials in the .env file:

  AZURE_OPENAI_ENDPOINT=your-endpoint-url
  AZURE_OPENAI_API_KEY=your-api-key
  AZURE_OPENAI_DEPLOYMENT_NAME=your-deployment-name
  AZURE_OPENAI_API_VERSION=2024-02-15-preview

  Usage

  Run the main script:

  python slogan_generator.py

  This will demonstrate:
  - General template usage
  - Bold template usage
  - Friendly template usage
  - Multiple product generation

  Prompt Templates

  Template 1: General Marketing Slogan

  Role: Professional marketing copywriter
  Generates: 3 slogans (max 10 words each)
  Best for: Most products and audiences

  Template 2: Bold & Impactful Slogan

  Role: Creative marketing specialist
  Generates: 3 slogans (max 8 words each)
  Best for: Products needing strong, action-oriented language

  Template 3: Friendly & Relatable Slogan

  Role: Friendly conversational copywriter
  Generates: 3 slogans (max 12 words each)
  Best for: Brands wanting warm, approachable messaging

  Project Structure

  m_slogan_gen/
  ├── prompt_library.py       # Prompt templates
  ├── slogan_generator.py     # Main application
  ├── requirements.txt        # Python dependencies
  ├── .env                    # Azure credentials
  └── README.md              # This file

  How It Works

  1. Prompt templates are defined in prompt_library.py
  2. Variables (product name, audience, tone) are inserted into templates
  3. Azure OpenAI API is called with the formatted prompt
  4. Generated slogans are returned and displayed

  3. Save

  ---

  ## STEP 6: Install Dependencies

  **What you need to do:**
  1. Open PyCharm terminal
  2. Navigate to your folder: `cd D:\agentic_ai\w3\m_slogan_gen`
  3. Run: `pip install -r requirements.txt`
