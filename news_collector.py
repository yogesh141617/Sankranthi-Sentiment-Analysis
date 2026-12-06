
import requests
import xml.etree.ElementTree as ET
from urllib.parse import quote_plus
import pandas as pd
import os

def fetch_news(state, region, category, limit=5):

    query = f"{category} {region} {state}"

    url = (
        "https://news.google.com/rss/search?q="
        f"{quote_plus(query)}"
        "&hl=en-IN&gl=IN&ceid=IN:en"
    )

    try:
        response = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=20
        )
        response.raise_for_status()

        root = ET.fromstring(response.content)
        articles = []

        for item in root.findall(".//item")[:limit]:
            source = item.find("source")

            articles.append({
                "state": state,
                "region": region,
                "category": category,
                "title": item.findtext("title", ""),
                "url": item.findtext("link", ""),
                "published_at": item.findtext("pubDate", ""),
                "publisher": source.text if source is not None else "Unknown"
            })

        return articles

    except Exception as error:
        print("Error:", error)
        return []


if __name__ == "__main__":

    print("Collecting Google News...\n")

    results = fetch_news(
        "Andhra Pradesh",
        "Vijayawada",
        "business",
        5
    )

    if results:

        folder = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(folder, "news_articles.csv")

        df = pd.DataFrame(results)
        df.to_csv(file_path, index=False, encoding="utf-8-sig")

        print("Articles collected:", len(results))
        print("CSV saved successfully!")
        print("Location:", file_path)

    else:
        print("No articles found.")
