import os
import json
from dotenv import load_dotenv
from google import genai

from .competitor_search import search_competitors

# Load API keys
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def run_competitor_research(business_name, location):

    # Step 1: Search using Tavily
    results = search_competitors(business_name, location)

    # Step 2: Prepare search results for Gemini
    search_data = []

    for result in results:
        search_data.append({
            "title": result.get("title", ""),
            "url": result.get("url", ""),
            "content": result.get("content", "")
        })

    # Step 3: Ask Gemini to analyse the results
    prompt = f"""
    You are a competitor research analyst.

    Business: {business_name}
    Location: {location}

    Analyse the following web search results.

    Identify the actual competitors of the given business.
    Extract their products, pricing and offers wherever available.

    Rules:
    - Use only information supported by the search results.
    - Do not invent prices, products or offers.
    - If information is unavailable, use an empty list.
    - Do not include the business itself as a competitor.
    - Include source URLs supporting the findings.

    Return valid JSON with this structure:

    {{
        "business_name": "{business_name}",
        "location": "{location}",
        "competitors": [
            {{
                "name": "",
                "products": [],
                "pricing": [],
                "offers": [],
                "source_urls": []
            }}
        ]
    }}

    Search results:
    {json.dumps(search_data, ensure_ascii=False)}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"}
    )

    # Step 4: Convert Gemini response into Python data
    report = json.loads(response.text)

    return report