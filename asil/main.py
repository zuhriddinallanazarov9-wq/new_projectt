import requests
from bs4 import BeautifulSoup
import json


res = requests.get("http://asilmedia.org/xfsearch/genre/%D0%B8%D1%81%D1%82%D0%BE%D1%80%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9/")
soup = BeautifulSoup(res.text, "html.parser")
box = soup.find("div", class_="main-side flx-fx")
containers = box.find_all("div", class_="poster")
data = []
for container in containers:
    title = container.find("header", class_="moviebox-meta").get_text(strip=True)
    link = container.find("a")["href"]
    data.append({
        "title": title,
        "link": link
    })
with open("asilmedia.json", "w", encoding="utf-8")as file:
    json.dump(data, file, ensure_ascii=False, indent=4)
