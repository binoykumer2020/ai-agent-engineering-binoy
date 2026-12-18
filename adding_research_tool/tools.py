import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs

def search_web(query, max_results=5):
    """
    Search Google using SerpApi.

    Args:
    query (str): The search query.
    max_results (int): The maximum number of results to return (1 to 100).

    Returns:
    list: Search results containing title, url, and snippet.

    """
    max_results = int(max_results)
    if not 1 <= max_results <= 100:
        raise ValueError("max_results must be between 1 and 100")

    api_key = os.environ.get("SERPAPI_API_KEY")
    if not api_key:
        raise RuntimeError("Set the SERPAPI_API_KEY environment variable before searching.")

    try:
        response = requests.get(
            "https://serpapi.com/search",
            params={"engine": "google", "q": query, "num": max_results, "api_key": api_key},
            timeout=20,
        )
    except requests.RequestException as exc:
        raise RuntimeError(f"SerpApi request failed ({type(exc).__name__}).") from None

    if response.status_code != 200:
        raise RuntimeError(
            f"SerpApi returned HTTP {response.status_code}; check your API key and search quota."
        )

    data = response.json()
    status = data.get("search_metadata", {}).get("status")
    if status != "Success":
        raise RuntimeError(f"SerpApi search did not succeed (status: {status}).")

    return [
        {
            "title": result.get("title", ""),
            "url": result["link"],
            "snippet": result.get("snippet", ""),
        }
        for result in data.get("organic_results", [])[:max_results]
        if result.get("link")
    ]

def read_webpage(url):
    """
    Download a webpage and extract its text content.

    Args:
    url: Webpage URL

    Returns:
    The text content of the webpage.

    """

    if url.startswith("//"):
        url = "https:" + url

    # Extract the real URL from duckduckgo redirect url

    parsed_url = urlparse(url)

    if "duckduckgo.com" in parsed_url.netloc:
         params = parse_qs(parsed_url.query)

         if "uddg" in params:
             url = params["uddg"][0]


    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=20)

    if response.status_code == 202:
         raise RuntimeError(f"Webpage returned HTTP 202: {url}")
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for element in soup(["script", "style", "noscript"]):
        element.decompose()

    text = soup.get_text("\n", strip=True)

    return text[:12000]


 



