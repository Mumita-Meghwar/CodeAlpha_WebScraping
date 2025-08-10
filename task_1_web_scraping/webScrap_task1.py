import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Base URL
url = "http://books.toscrape.com/catalogue/page-{}.html"

titles = []
prices = []
availability = []

# Scrape first 2 pages for demo
for page in range(1, 3):
    res = requests.get(url.format(page))
    soup = BeautifulSoup(res.text, 'html.parser')
    
    for book in soup.find_all('article', class_='product_pod'):
        titles.append(book.h3.a['title'])
        prices.append(book.find('p', class_='price_color').text)
        availability.append(book.find('p', class_='instock availability').text.strip())

# Create DataFrame
df = pd.DataFrame({"Title": titles, "Price": prices, "Availability": availability})

# Save in same folder as script with correct encoding
script_dir = os.path.dirname(os.path.abspath(__file__))
df.to_csv(os.path.join(script_dir, "books.csv"), index=False, encoding='utf-8-sig')
df.to_excel(os.path.join(script_dir, "books.xlsx"), index=False)

print("Scraping completed! Files saved in:", script_dir)
