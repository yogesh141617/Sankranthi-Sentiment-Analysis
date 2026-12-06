
DATA_SOURCES = {
    "cultural": [
        {
            "name": "Press Information Bureau",
            "url": "https://pib.gov.in",
            "type": "government_news"
        },
        {
            "name": "Google News",
            "url": "https://news.google.com",
            "type": "news"
        }
    ],

    "business": [
        {
            "name": "Google News",
            "url": "https://news.google.com",
            "type": "business_news"
        },
        {
            "name": "Press Information Bureau",
            "url": "https://pib.gov.in",
            "type": "government_news"
        }
    ],

    "harvesting": [
        {
            "name": "AGMARKNET",
            "url": "https://agmarknet.gov.in",
            "type": "agricultural_market_data"
        },
        {
            "name": "e-NAM",
            "url": "https://enam.gov.in/web/",
            "type": "agricultural_trading"
        },
        {
            "name": "IMD",
            "url": "https://mausam.imd.gov.in",
            "type": "weather_data"
        },
        {
            "name": "Data.gov.in",
            "url": "https://data.gov.in",
            "type": "government_data"
        }
    ]
}


if __name__ == "__main__":
    for category, sources in DATA_SOURCES.items():
        print(f"\n{category.upper()} SOURCES")

        for source in sources:
            print(f"- {source['name']}: {source['url']}")
