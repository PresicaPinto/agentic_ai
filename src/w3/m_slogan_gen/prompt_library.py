# Prompt Library for Marketing Slogan Generator

# Template 1: General Marketing Slogan
PROMPT_TEMPLATE_1 = """
 You are a professional marketing copywriter with expertise in creating
 catchy, memorable slogans.

 Task: Generate 3 short marketing slogans for the following product.

 Product: {product_name}
 Target Audience: {target_audience}
 Tone: {tone}

 Constraints:
 - Each slogan must be maximum 10 words
 - Make it catchy and memorable
 - No false or exaggerated claims
 - Tailor the language to the target audience
 - Match the requested tone

 Output format: Return only the 3 slogans, one per line.
 """

# Template 2: Bold & Impactful Slogan
PROMPT_TEMPLATE_2 = """
 You are a creative marketing specialist known for bold, impactful advertising
  campaigns.

 Task: Create 3 powerful marketing slogans that will grab attention.

 Product: {product_name}
 Target Audience: {target_audience}

 Constraints:
 - Maximum 8 words per slogan
 - Use strong, action-oriented language
 - Be bold and confident
 - Avoid clichés
 - Make it memorable

 Output format: Return only the 3 slogans, one per line.
 """

# Template 3: Friendly & Relatable Slogan
PROMPT_TEMPLATE_3 = """
 You are a friendly marketing copywriter who specializes in relatable,
 conversational advertising.

 Task: Generate 3 warm and approachable marketing slogans.

 Product: {product_name}
 Target Audience: {target_audience}
 Brand Personality: {brand_personality}

 Constraints:
 - Maximum 12 words per slogan
 - Use conversational, everyday language
 - Make it feel personal and authentic
 - No corporate jargon
 - Include an emotional connection

 Output format: Return only the 3 slogans, one per line.
 """

# Dictionary to store all templates
PROMPT_TEMPLATES = {
    "general": PROMPT_TEMPLATE_1,
    "bold": PROMPT_TEMPLATE_2,
    "friendly": PROMPT_TEMPLATE_3
}
