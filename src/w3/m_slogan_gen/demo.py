from slogan_generator import SloganGenerator

generator = SloganGenerator()

print("Testing Prompt Templates with Azure OpenAI API")
print("=" * 50)

print("\n1. General Template Test:")
result1 = generator.generate_slogan(
    "general",
    product_name="SmartWatch Pro",
    target_audience="Tech enthusiasts",
    tone="Modern"
)
print(result1)

print("\n2. Bold Template Test:")
result2 = generator.generate_slogan(
    "bold",
    product_name="Energy Blast Drink",
    target_audience="Athletes"
)
print(result2)

print("\n3. Friendly Template Test:")
result3 = generator.generate_slogan(
    "friendly",
    product_name="CozyHome Blankets",
    target_audience="Families",
    brand_personality="Warm and inviting"
)
print(result3)
