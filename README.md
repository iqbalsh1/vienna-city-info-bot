# 🗺️ Vienna City Info Bot

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?logo=openai)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A CLI-based AI tourism assistant for City (Vienna). Ask natural language questions
and get grounded, data-driven answers - powered by OpenAI and a local POI dataset.

![Demo](assets/demo1.png)
![Demo](assets/demo2.png)

---

## How It Works

1. Loads a curated Vienna POI dataset (`vienna_poi.csv`)
2. User selects a category (Museum, Park, Palace…)
3. Top 10 matching places are injected into a prompt as context
4. GPT-4o-mini answers the user's question using **only** that context
5. No hallucinated places - the bot is grounded in real local data

---

## Quickstart

### Prerequisites
- Python 3.10+
- An OpenAI API key → [platform.openai.com](https://platform.openai.com)

### Installation

```bash
git clone https://github.com/iqbalsh1/vienna-city-info-bot.git
cd vienna-city-info-bot
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux
pip install -r requirements.txt
```

### Configuration

```bash
cp .env.example .env
# Open .env and add your key:
# OPENAI_API_KEY=sk-...
```

### Run

```bash
python src/city_info_bot.py
```

---

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| OpenAI API | GPT-4o-mini for answers |
| pandas | CSV loading and filtering |
| python-dotenv | Secure API key management |

---

## Project Structure
```text
vienna-city-info-bot/

├── data/vienna_poi.csv     # POI dataset

├── src/city_info_bot.py    # Main bot logic

├── assets/demo.png         # Terminal screenshot

├── .env.example            # API key template

└── requirements.txt        # Dependencies
```

---


## License

MIT - free to use, modify, and distribute.