import requests
from bs4 import BeautifulSoup
import json


res = requests.get("https://www.fandango.com/movies-in-theaters?GenreFilter=Drama")
soup = BeautifulSoup(res.text, "html.parser")
box = soup.find("div", class_="row dark__section")
containers = box.find_all("li", class_="poster-card poster-card__fluid browse-movielist--item dark__section")
data = []
for container in containers:
    title = container.find("div", class_="poster-card--title-block").get_text()
    link = container.find("a")["href"]
    img = container.find("img")["src"]
    data.append({
        "title": title,
        "link": link,
        "img": img
    })
with open("drama.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)
