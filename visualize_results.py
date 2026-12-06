import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("final_sentiment_results.csv")

df["Sentiment"].value_counts().plot(
    kind="bar",
    title="News Sentiment Distribution"
)

plt.xlabel("Sentiment")
plt.ylabel("Number of Articles")
plt.tight_layout()
plt.show()