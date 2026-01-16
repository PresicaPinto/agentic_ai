
  # Customer Support Response Generator - Week 4 Assignment

  An enterprise-grade prompt-based AI system that generates professional, polite, and safe customer support responses using Azure OpenAI.

  ## Features

  - 3 reusable prompt templates (General, Technical, Friendly)
  - Dynamic variable injection (customer query, product, issue type)
  - Azure OpenAI API integration
  - Built-in safety constraints (no false promises, empathy, professionalism)
  - Suitable for enterprise customer communication

  ## Prompt Templates

  ### Template 1: General Support
  Role: Senior customer service representative
  Best for: Most customer inquiries (billing, delivery, general issues)
  Constraints: Empathy, no false promises, max 100 words

  ### Template 2: Technical Support
  Role: Technical support specialist
  Best for: Technical troubleshooting, app issues, software problems
  Constraints: Clear steps, simple language, max 120 words

  ### Template 3: Friendly Support
  Role: Warm, personalized support agent
  Best for: Building customer relationships, sensitive situations
  Constraints: Conversational tone, personalized, max 90 words

  ## Installation

  1. Install dependencies:
  ```bash
  pip install -r requirements.txt

  2. Configure Azure credentials in .env:
  AZURE_OPENAI_ENDPOINT=your-endpoint
  AZURE_OPENAI_API_KEY=your-api-key
  AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4.1
  AZURE_OPENAI_API_VERSION=2024-02-15-preview

  Usage

  Run the demo:
  python support_generator.py

  Safety Constraints

  All templates include enterprise-grade safety measures:
  - No false promises or guarantees
  - No legal or financial advice
  - No blaming customers or company
  - Clear, simple language
  - Professional and empathetic tone
  - Response length limits

  Project Structure

  customer_support_gen/
  ├── prompt_library.py       # Support prompt templates
  ├── support_generator.py    # Main application
  ├── requirements.txt        # Dependencies
  ├── .env                    # Azure credentials
  └── README.md              # This file

  How It Works

  1. Customer query is received
  2. Appropriate prompt template is selected
  3. Variables are injected (query, product, issue type)
  4. Azure OpenAI API generates response
  5. Professional, safe response is returned