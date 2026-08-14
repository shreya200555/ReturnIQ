import os
import json
from google import genai


def generate_ai_insights(analysis, suspicious_customers):
    """
    Send analyzed return data to Gemini and generate
    business insights.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in the .env file.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are an AI business analyst for an e-commerce company.

Analyze the following return data and provide useful business insights.

Return Analysis:
{json.dumps(analysis, indent=2)}

Suspicious Customers:
{json.dumps(suspicious_customers, indent=2)}

Provide:
1. The most important return patterns.
2. The biggest problems the business should investigate.
3. Possible reasons behind the return patterns.
4. Product or category improvement recommendations.
5. A short overall conclusion.

Keep the response clear, concise, and business-oriented.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text