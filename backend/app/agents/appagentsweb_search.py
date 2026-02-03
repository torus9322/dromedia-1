import requests
from bs4 import BeautifulSoup

def web_search(query: str, max_results: int = 5):
    url = "https://duckduckgo.com/html/"
    params = {"q": query}

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, params=params, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    results = []
    for result in soup.select(".result__title")[:max_results]:
        title = result.get_text(strip=True)
        link = result.find("a")["href"]
        results.append(f"{title} — {link}")

    return results
