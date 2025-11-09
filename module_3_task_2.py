import requests
from bs4 import BeautifulSoup
import json
import time
import sys
sys.stdout.reconfigure(encoding='utf-8')

BASE_URL = "http://quotes.toscrape.com"

quotes_data = []
authors_data = {}
next_page = "/page/1/"

while next_page:
    url = BASE_URL + next_page
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "lxml")

    quotes = soup.find_all("div", class_="quote")

    for q in quotes:
        text = q.find("span", class_="text").get_text(strip=True)
        author = q.find("small", class_="author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in q.find_all("a", class_="tag")]

        # Додаємо цитату
        quotes_data.append({
            "tags": tags,
            "author": author,
            "quote": text
        })

        # Якщо автора ще не парсили — збираємо його інформацію
        if author not in authors_data:
            author_link = q.find("a")["href"]
            author_url = BASE_URL + author_link
            author_page = requests.get(author_url)
            author_soup = BeautifulSoup(author_page.text, "lxml")

            fullname = author_soup.find("h3", class_="author-title").get_text(strip=True)
            born_date = author_soup.find("span", class_="author-born-date").get_text(strip=True)
            born_location = author_soup.find("span", class_="author-born-location").get_text(strip=True)
            description = author_soup.find("div", class_="author-description").get_text(strip=True)

            authors_data[author] = {
                "fullname": fullname,
                "born_date": born_date,
                "born_location": born_location,
                "description": description
            }

            # Невелика пауза, щоб не перевантажувати сайт
            time.sleep(0.2)

    # Шукаємо кнопку "Next"
    next_btn = soup.find("li", class_="next")
    if next_btn:
        next_page = next_btn.find("a")["href"]
    else:
        next_page = None

# Запис у файли
with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(quotes_data, f, ensure_ascii=False, indent=2)

with open("authors.json", "w", encoding="utf-8") as f:
    json.dump(list(authors_data.values()), f, ensure_ascii=False, indent=2)

print("✅ Дані успішно збережено у 'quotes.json' та 'authors.json'")
