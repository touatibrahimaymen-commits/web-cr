import csv
import time
import requests
from bs4 import BeautifulSoup
from config import CATEGORIES, BASE_URL

OUTPUT_FILE = "iot_business_news_master_dataset.csv"

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})


def scrape_category(category):
    print(f"\nStarting category: {category}")

    page_number = 1
    category_results = []

    while True:
        url = BASE_URL.format(category, page_number)
        print(f"Scraping {category} - Page {page_number}")

        try:
            response = session.get(url, timeout=20)

            if response.status_code != 200:
                print(f"End of pages for {category}")
                break

            soup = BeautifulSoup(response.text, "html.parser")
            posts = soup.select("ul.cat-grid > li")

            if not posts:
                print(f"No more posts in {category}")
                break

            for post in posts:
                title_tag = post.select_one("h2.cat-grid-title a")
                title = title_tag.get_text(strip=True) if title_tag else "N/A"
                article_url = title_tag["href"] if title_tag else "N/A"

                date_tag = post.select_one("time.entry-date")
                date = date_tag.get_text(strip=True) if date_tag else "N/A"

                author_tag = post.select_one("div.author-link a")
                author = author_tag.get_text(strip=True) if author_tag else "N/A"

                summary_tag = post.select_one("div.entry-content.cat-list-meta p")
                summary = summary_tag.get_text(strip=True) if summary_tag else "N/A"

                category_results.append([
                    title,
                    date,
                    author,
                    summary,
                    article_url,
                    category  # <-- Source Category Added
                ])

            page_number += 1
            time.sleep(1)

        except Exception as e:
            print(f"Error in {category} page {page_number}: {e}")
            break

    print(f"Collected {len(category_results)} articles from {category}")
    return category_results


def main():
    all_results = []
    seen_urls = set()  # Prevent duplicates

    for category in CATEGORIES:
        category_data = scrape_category(category)

        for row in category_data:
            if row[4] not in seen_urls:
                seen_urls.add(row[4])
                all_results.append(row)

    print(f"\nTotal unique articles collected: {len(all_results)}")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Title",
            "Date",
            "Author",
            "Summary",
            "URL",
            "Source_Category"
        ])
        writer.writerows(all_results)

    print(f"\nMaster dataset saved as: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()