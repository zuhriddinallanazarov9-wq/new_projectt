import requests
from bs4 import BeautifulSoup
import json



res = requests.get("https://upg.uz/category/monitory")
soup = BeautifulSoup(res.text, "html.parser")
box = soup.find("div", class_="infinite-scroll-component row")
containers = box.find_all("div", class_="col-6 col-md-4 col-lg-4 col-xl-3 mb-4")
data = []
for container in containers:
    title = container.find("div", class_="wrapper-element").get_text()
    img = container.find("img")["src"]
    data.append({
        "title": title,
        "img": img
    })
with open("upg.json", "w" , encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)
    




