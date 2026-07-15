import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://quotes.toscrape.com"

# Send request
response = requests.get(url)

# Create BeautifulSoup object
soup = BeautifulSoup(response.text, "html.parser")

# Find all quotes
quotes = soup.find_all("span", class_="text")

print("Quotes from Website:\n")

for i, quote in enumerate(quotes, start=1):
    print(f"{i}. {quote.text}")
