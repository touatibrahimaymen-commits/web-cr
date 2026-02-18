import requests
from bs4 import BeautifulSoup

BASE_SITEMAP = "https://iotwebplanet.com/sitemap.xml"

response = requests.get(BASE_SITEMAP)
soup = BeautifulSoup(response.text, "xml")

sitemap_links = [loc.text for loc in soup.find_all("loc")]

product_urls = []

for sitemap in sitemap_links:
    if "product" in sitemap:
        print(f"Checking: {sitemap}")

        res = requests.get(sitemap)
        sitemap_soup = BeautifulSoup(res.text, "xml")

        urls = [loc.text for loc in sitemap_soup.find_all("loc")]
        product_urls.extend(urls)

print(f"\nTotal products found: {len(product_urls)}")

with open("product_urls.txt", "w", encoding="utf-8") as f:
    for url in product_urls:
        f.write(url + "\n")

print("Done.")
