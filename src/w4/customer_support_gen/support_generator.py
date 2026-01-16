import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from prompt_library import SUPPORT_PROMPTS

load_dotenv('D:/agentic_ai/.env')

AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")


class CustomerSupportGenerator:
    def __init__(self):
        self.client = AzureOpenAI(
            azure_endpoint=AZURE_ENDPOINT,
            api_key=API_KEY,
            api_version=API_VERSION
        )

    def generate_response(self, template_name, **variables):
        prompt_template = SUPPORT_PROMPTS.get(template_name)

        if not prompt_template:
            return f"Error: Template '{template_name}' not found."

        try:
            prompt = prompt_template.format(**variables)
        except KeyError as e:
            return f"Error: Missing variable {e}"

        try:
            response = self.client.chat.completions.create(
                model=DEPLOYMENT_NAME,
                messages=[
                    {"role": "system", "content": "You are a professional customer support agent."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.7
            )

            support_response = response.choices[0].message.content
            return support_response

        except Exception as e:
            return f"Error calling Azure OpenAI API: {str(e)}"

    def generate_multiple_responses(self, queries_list, template_name="general"):
        results = {}

        for query_info in queries_list:
            query = query_info.get("customer_query", "Unknown Query")
            response = self.generate_response(template_name, **query_info)
            results[query[:50] + "..."] = response

        return results


def main():
    generator = CustomerSupportGenerator()

    print("=" * 70)
    print("Customer Support Response Generator - Demo")
    print("=" * 70)

    print("\n[Example 1] General Template - Delivery Issue")
    print("-" * 70)

    response1 = generator.generate_response(
        template_name="general",
        customer_query="I ordered a laptop last week and it still hasn't arrived. The tracking shows no updates for 5 days. This is ridiculous!",
        product_name = "Dell XPS 15 Laptop",
        issue_type = "delivery"
    )
    print(response1)

    print("\n[Example 2] Technical Template - Software Issue")
    print("-" * 70)

    response2 = generator.generate_response(
        template_name="technical",
        customer_query="Your app keeps crashing every time I try to save my work. I've lost important data twice now!",
        product_name="CloudSync Pro App",
        technical_issue="app_crashing"
    )
    print(response2)

    print("\n[Example 3] Friendly Template - Billing Question")
    print("-" * 70)

    response3 = generator.generate_response(
        template_name="friendly",
        customer_query="I was charged twice for my subscription this month. Can you help me understand what happened?",
        product_name="Premium Streaming Service",
        customer_name="Sarah"
    )
    print(response3)

    print("\n[Example 4] Multiple Customer Queries")
    print("-" * 70)

    queries = [
        {
            "customer_query": "The product I received is damaged. The box was crushed and the screen is cracked.",
            "product_name": "Samsung 65-inch TV",
            "issue_type": "damaged_item"
        },
        {
            "customer_query": "I can't log into my account. It says my password is wrong but I'm using the correct one.",
            "product_name": "Online Banking Portal",
            "issue_type": "login_issue"
        }
    ]

    results = generator.generate_multiple_responses(queries, "general")

    for query, response in results.items():
        print(f"\nQuery: {query}")
        print(response)


if __name__ == "__main__":
    main()