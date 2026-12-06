
import os
import json
import pandas as pd
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key
load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Load prompt from JSON
with open("sentiment_prompt.json", "r", encoding="utf-8") as file:
    prompt_config = json.load(file)

# Read news CSV
df = pd.read_csv("news_articles.csv")

def analyse_sentiment(title):

    instructions = "\n".join(
        f"- {item}" for item in prompt_config["instructions"]
    )

    categories = ", ".join(
        prompt_config["sentiment_categories"]
    )

    output_format = "\n".join(
        f"{key}: {value}"
        for key, value in prompt_config["output_format"].items()
    )

    prompt = f"""
    Task: {prompt_config['task']}

    {prompt_config['prompt']}

    Instructions:
    {instructions}

    Allowed sentiments: {categories}

    Headline: {title}

    Return your answer in this format:
    {output_format}
    """

    response = llm.invoke(prompt)
    return response.text

# Analyse all headlines
results = []

for title in df["title"]:
    try:
        result = analyse_sentiment(title)
        results.append(result)
        print(f"Analysed: {title}")

    except Exception as e:
        results.append(f"Error: {e}")
        print(f"Failed: {title}")

# Save results
df["Gemini_Analysis"] = results

df.to_csv("gemini_sentiment_results.csv", index=False)

print("\nSentiment analysis completed!")
print("Output saved: gemini_sentiment_results.csv")