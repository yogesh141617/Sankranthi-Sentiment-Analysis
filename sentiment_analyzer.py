
import pandas as pd
from textblob import TextBlob

# Read collected news
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "news_articles.csv")

df = pd.read_csv(file_path)

# Sentiment analysis function
def analyze_sentiment(text):
    polarity = TextBlob(str(text)).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Analyze headlines
df["Sentiment"] = df["title"].apply(analyze_sentiment)

# Save results
df.to_csv("sentiment_results.csv", index=False)

print("\nSentiment Analysis Completed!")
print(df[["title", "Sentiment"]])

print("\nSentiment Distribution:")
print(df["Sentiment"].value_counts())
