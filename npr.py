import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time
import random
import pandas as pd

options = Options()
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)

data = {
        'Title': [],
        'Type': [],
        'Description': []
            }

try:
    url = 'https://www.npr.org/sections/news/'
    print("Accessing NPR News page...")

    driver.get(url)

    time.sleep(random.uniform(3, 5))
    soup = BeautifulSoup(driver.page_source, 'html.parser')

    articles = soup.select('article.item.has-image')

    for article in articles:
        titles = article.select('h2.title')
        types = article.select('h3.slug')
        descriptions = article.select('p.teaser')

        for i in range (min(len(titles), len(types), len(descriptions))):
            title = titles[i].get_text(strip=True) if i < len(titles) else 'N/A'
            type_ = types[i].get_text(strip=True) if i < len(types) else 'N/A'
            description = descriptions[i].get_text(strip=True) if i < len(descriptions) else 'N/A'

            data['Title'].append(title)
            data['Type'].append(type_)
            data['Description'].append(description)

            print(f"Title: {title}")
            print(f"Type: {type_}")
            print(f"Description: {description}")
            print("-" * 40)

    df = pd.DataFrame(data)
    df.to_csv('npr_news.csv', index=False)
    df.to_excel('npr_news.xlsx', index=False)
    print("Data saved to npr_news.csv and npr_news.xlsx")

except Exception as e:
    print(f"An error occurred: {e}")
finally:
    driver.quit()
