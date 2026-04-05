import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

data = []

# Loop through multiple pages
for page in range(1, 6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.p["class"][1]

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("books_data.csv", index=False)

print("✅ Scraping completed! Data saved to books_data.csv")