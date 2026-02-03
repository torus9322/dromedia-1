from playwright.sync_api import sync_playwright

def web_search(query):
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"https://www.google.com/search?q={query}")
        titles = page.query_selector_all("h3")
        for t in titles[:5]:
            results.append(t.inner_text())
        browser.close()
    return results
