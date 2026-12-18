from tools import search_web, read_webpage
import requests

results = search_web("AI agents software development", max_results=3)

print("\nSEARCH RESULTS\n")

for result in results:
    print(f"Title: {result['title']}")
    print(f"URL: {result['url']}")
    print(f"Snippet: {result['snippet']}\n")

    try:
        text = read_webpage(result["url"])
        print("\nWEBPAGE TEXT\n")
        print(text[:2000])
    except requests.RequestException as error:
        print(f"Could not read this webpage: {error}")