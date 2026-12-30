import requests 

URL = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "ResearchAgentTutorial/1.0(https://www.ashucodinglab.com)"}

def get(**params):
    params = {"action": "query", "format": "json", **params}
    response = requests.get(URL, params=params, headers=HEADERS, timeout=20)
    response.raise_for_status()
    data = response.json()
    if "error" in data:
        raise RuntimeError(data["error"]["info"])
    return data["query"]


def search_wikipedia(query):
    hits = get(list="search", srsearch=query, srlimit=5)["search"]
    return "\n".join(hit["title"] for hit in hits)


def read_page(title):
    pages = get(prop="extracts", explaintext=1, redirects=1, titles=title)["pages"]
    page = next(iter(pages.values()))
    return page.get("extract", "This page does not exist.")[:6000]

