import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

headlines = soup.find_all("h2")

with open("headlines.txt", "w", encoding="utf-8") as file:
    for h in headlines:
        text = h.text.strip()
        if text:
            file.write(text + "\n")
            print(text)
