# scraper/scraper.py

import requests
from bs4 import BeautifulSoup

def scrape_data(keyword):
    url = f"https://news.google.com/search?q={keyword}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    
    soup = BeautifulSoup(response.text, 'html.parser')
    articles = soup.select('article')

    data = []
    for article in articles[:10]:
        title = article.text.strip()
        data.append({'title': title})

    return data
