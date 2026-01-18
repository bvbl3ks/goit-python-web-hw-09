import json
import requests
from bs4 import BeautifulSoup

BASE_URL = "http://quotes.toscrape.com"

quotes_data = []
authors_data = {}

page_url = "/page/1/"
while page_url:
    print(f"Скрапим сторінку: {page_url}")
    response = requests.get(BASE_URL + page_url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    for quote in soup.select(".quote"):
        text = quote.select_one(".text").get_text(strip=True)
        author_name = quote.select_one(".author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote.select(".tags a.tag")]
        
        quotes_data.append({
            "tags": tags,
            "author": author_name,
            "quote": text
        })
        
        if author_name not in authors_data:
            author_link = quote.select_one("span a")["href"]
            author_resp = requests.get(BASE_URL + author_link)
            author_soup = BeautifulSoup(author_resp.text, "html.parser")
            born_date = author_soup.select_one(".author-born-date").get_text(strip=True)
            born_location = author_soup.select_one(".author-born-location").get_text(strip=True)
            description = author_soup.select_one(".author-description").get_text(strip=True)
            
            authors_data[author_name] = {
                "fullname": author_name,
                "born_date": born_date,
                "born_location": born_location,
                "description": description
            }
    
    next_page = soup.select_one(".pager .next a")
    page_url = next_page["href"] if next_page else None

with open("quotes.json", "w", encoding="utf-8") as f:
    json.dump(quotes_data, f, ensure_ascii=False, indent=4)

with open("authors.json", "w", encoding="utf-8") as f:
    json.dump(list(authors_data.values()), f, ensure_ascii=False, indent=4)

print("Скрапінг завершен! Файли quotes.json и authors.json создані.")
