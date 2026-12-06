
import pandas as pd
import re

df = pd.read_csv("gemini_sentiment_results.csv")

def extract_sentiment(text):
    match = re.search(
        r"Sentiment:\s*(Positive|Negative|Neutral)",
        str(text),
        re.IGNORECASE
    )
    return match.group(1).capitalize() if match else "Unknown"

def extract_reasoning(text):
    match = re.search(
        r"Reasoning:\s*(.*)",
        str(text),
        re.IGNORECASE | re.DOTALL
    )
    return match.group(1).strip() if match else "Not available"

df["Sentiment"] = df["Gemini_Analysis"].apply(extract_sentiment)
df["Reasoning"] = df["Gemini_Analysis"].apply(extract_reasoning)

df.drop(columns=["Gemini_Analysis"], inplace=True)

df.to_csv("final_sentiment_results.csv", index=False)

print("Clean dataset created successfully!")
print("\nSentiment Distribution:")
print(df["Sentiment"].value_counts())

print("\nColumns:", df.columns.tolist())
print("\nSaved: final_sentiment_results.csv")
