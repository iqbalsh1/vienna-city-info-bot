import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI


# -----------------------------
# 1. Load the CSV file
# -----------------------------

try:
    df = pd.read_csv("data/city_poi.csv")
except UnicodeDecodeError:
    df = pd.read_csv("data/city_poi.csv", encoding="latin1")


# -----------------------------
# 2. Load OpenAI API key
# -----------------------------

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("ERROR: OPENAI_API_KEY was not found.")
    print("Make sure your .env file is in the same folder as this script.")
    exit()

client = OpenAI(api_key=api_key)


# -----------------------------
# 3. Start bot
# -----------------------------

print("\nVienna City Info Bot")
print("--------------------")
print(f"Loaded {len(df)} places from the dataset.")

print("\nAvailable categories:")

for category_name in sorted(df["category"].dropna().unique()):
    print("-", category_name)


# -----------------------------
# 4. Ask user for category
# -----------------------------

category = input("\nChoose a category, e.g. Museum, Park, Palace: ")


# -----------------------------
# 5. Filter dataset
# -----------------------------

filtered = df[
    df["category"].str.contains(
        category,
        case=False,
        na=False
    )
]

if filtered.empty:
    print("\nNo places found for this category.")
    print("Please try again with one of the listed categories.")
    exit()

small = filtered.head(10)


# -----------------------------
# 6. Build context
# -----------------------------

context = ""

for _, row in small.iterrows():
    context += f"""
Name: {row['name']}
Category: {row['category']}
District: {row['district']}
Neighborhood: {row['neighborhood']}
Address: {row['address']}
Description: {row['short_description']}
Suitable For: {row['suitable_for']}
Tags: {row['tags']}

"""


# -----------------------------
# 7. Ask user question
# -----------------------------

question = input("\nAsk about Vienna: ")


# -----------------------------
# 8. Build prompt
# -----------------------------

prompt = f"""
You are a friendly Vienna tourism assistant.

Use ONLY the places listed below.
Do not invent places that are not in the list.

Places:
{context}

Question:
{question}

Answer in a helpful, practical, and concise way.
"""


# -----------------------------
# 9. Call OpenAI API
# -----------------------------

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful Vienna travel guide."
        },
        {
            "role": "user",
            "content": prompt
        }
    ],
    temperature=0.3,
    max_tokens=400
)


# -----------------------------
# 10. Print answer
# -----------------------------

answer = response.choices[0].message.content

print("\nAnswer:")
print("-----------")
print(answer)