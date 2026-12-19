from agents.competitor_search import search_competitors

results = search_competitors("Starbucks", "mumbai")

for result in results:
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"])
    print("-" * 50)