import requests
from bs4 import BeautifulSoup
import json

res = requests.get("https://qalampir.uz/news/category/sport")
soup = BeautifulSoup(res.content, "html.parser")
box = soup.find("div", class_="row g-4")
containers = box.find_all("div", class_="col-lg-4 col-md-6")
data = []
for container in containers:
    title = container.find("div", class_="news-card-content").get_text()
    link = container.find("a")["href"]
    img = container.find("img")["src"]
    data.append({
        "title": title,
        "link":link,
        "img": img
    })
with open("qalampir_uz.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)
