# 📝 Quotes to CSV Scraper

A simple Python web scraping project that extracts **quotes and their authors** from [Quotes to Scrape](https://quotes.toscrape.com/) using **BeautifulSoup** and saves them in a structured CSV file.

---

## 🚀 Features
- Scrapes quotes and authors from [quotes.toscrape.com](https://quotes.toscrape.com/)
- Cleans and extracts only text (no HTML tags)
- Saves data into a **CSV file** (`quotes.csv`)
- Uses only standard Python libraries: `requests`, `bs4`, and `csv`

---

## 📂 Project Structure
```
quotes-to-csv-scraper/
│
├── quotes_scraper.py # Main scraper script
├── quotes.csv # Output file (auto-generated)
└── README.md # Project documentation
```
---

## 🧠 Example Code
```
import requests
from bs4 import BeautifulSoup
import csv

URL = "https://quotes.toscrape.com/"
res = requests.get(URL)
soup = BeautifulSoup(res.text, "html.parser")

quotes = soup.find_all("div", class_="quote")

with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["quote", "author"])
    for q in quotes:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        writer.writerow([text, author])

print("✅ Quotes successfully saved to quotes.csv")
```