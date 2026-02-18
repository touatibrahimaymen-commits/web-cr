import csv
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor, as_completed

with open("product_urls.txt", "r", encoding="utf-8") as f:
    product_urls = [
        line.strip()
        for line in f
        if "/product/" in line.strip()
    ]

print(f"Filtered product URLs: {len(product_urls)}")
print(product_urls[:5])

session = requests.Session()
session.headers.update({"User-Agent": "Mozilla/5.0"})

def scrape_product(url):
    response = session.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "lxml")

    name = soup.find("h2", class_="product_title")
    price = soup.find(class_="price")

    return [
        name.get_text(strip=True) if name else "N/A",
        price.get_text(strip=True) if price else "N/A",
        url
    ]

results = []

with ThreadPoolExecutor(max_workers=15) as executor:
    futures = [executor.submit(scrape_product, url) for url in product_urls]

    for i, future in enumerate(as_completed(futures), 1):
        result = future.result()
        if result:
            results.append(result)
        print(f"[{i}/{len(product_urls)}] Done")

with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Price", "URL"])
    writer.writerows(results)

print("Finished.")
