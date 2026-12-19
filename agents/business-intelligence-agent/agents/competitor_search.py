
import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("TAVILY_API_KEY is missing from .env")

client = TavilyClient(api_key=api_key)


def search_competitors(business_name, location):
    query = (
        f"Main competitors of {business_name} in {location}, "
        "their products, pricing and offers"
    )

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    return response.get("results", [])
