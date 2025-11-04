# Import dependencies
import requests
from bs4 import BeautifulSoup
import csv

# Target URL
URL = "https://quotes.toscrape.com/"

# Sending request and html parsing
res  = requests.get(URL)
soup = BeautifulSoup(res.text, "html.parser")

# Finding all quote blocks
quotes = soup.find_all("dev", class_ = "quotes")

# Prepare CSV file
with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    # Write header
    writer.writerow(["quote", "author"])
    
    # Extract data and write each row
    for q in quotes:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        writer.writerow([text, author])

print("Quotes successfully saved to quotes.csv")
