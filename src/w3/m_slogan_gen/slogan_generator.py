import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from prompt_library import PROMPT_TEMPLATES

load_dotenv('../../.env')

AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")


class SloganGenerator:
    def __init__(self):
        self.client = AzureOpenAI(
            azure_endpoint=AZURE_ENDPOINT,
            api_key=API_KEY,
            api_version=API_VERSION
        )

    def generate_slogan(self, template_name, **variables):
        prompt_template = PROMPT_TEMPLATES.get(template_name)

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
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )

            slogans = response.choices[0].message.content
            return slogans

        except Exception as e:
            return f"Error calling Azure OpenAI API: {str(e)}"

    def generate_multiple_products(self, products_info,
                                   template_name="general"):
        results = {}

        for product_info in products_info:
            product_name = product_info.get("product_name", "Unknown Product ")
            slogans = self.generate_slogan(template_name, **product_info)
            results[product_name] = slogans

        return results


def main():
    generator = SloganGenerator()

    print("=" * 60)
    print("Marketing Slogan Generator - Demo")
    print("=" * 60)

    print("\n[Example 1] General Template - Coffee Shop")
    print("-" * 60)

    slogans1 = generator.generate_slogan(
        template_name="general",
        product_name="Artisan Coffee Shop",
        target_audience="Working professionals",
        tone="Professional yet warm"
    )
    print(slogans1)

    print("\n[Example 2] Bold Template - Fitness App")
    print("-" * 60)

    slogans2 = generator.generate_slogan(
        template_name="bold",
        product_name="FitLife Pro App",
        target_audience="Fitness enthusiasts"
    )
    print(slogans2)

    print("\n[Example 3] Friendly Template - Pet Food")
    print("-" * 60)

    slogans3 = generator.generate_slogan(
        template_name="friendly",
        product_name="Paws Premium Pet Food",
        target_audience="Pet owners",
        brand_personality="Caring and trustworthy"
    )
    print(slogans3)

    print("\n[Example 4] Multiple Products")
    print("-" * 60)

    products = [
        {
            "product_name": "CloudSync Pro",
            "target_audience": "Small business owners",
            "tone": "Professional"
        },
        {
            "product_name": "GreenEarth Water Bottle",
            "target_audience": "Eco-conscious consumers",
            "tone": "Inspiring"
        }
    ]

    results = generator.generate_multiple_products(products, "general")

    for product, slogans in results.items():
        print(f"\n{product}:")
        print(slogans)


if __name__ == "__main__":
    main()