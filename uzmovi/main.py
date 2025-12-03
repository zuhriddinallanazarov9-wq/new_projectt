import requests
from bs4 import BeautifulSoup
import json



res = requests.get("https://uzmovi.tv/fantastika")
soup = BeautifulSoup(res.text, "html.parser")
box = soup.find("div", class_="col-xs-12")
containers = box.find_all("div", class_="shortstory-in")
data = []
for container in containers:
    title = container.find("div", class_="short-content").get_text(strip=True)
    link = container.find("a")["href"]
    img = container.find("img")["src"]
    data.append({
        "title": title,
        "link": link,
        "img": img
    })

res2 = requests.get("https://uzmovi.tv/fantastika/page/2")
soup2 = BeautifulSoup(res.text, "html.parser")
box2 = soup.find("div", class_="col-xs-12")
containers2 = box.find_all("div", class_="shortstory-in")
data2 = []
for container2 in containers2:
    title2 = container2.find("div", class_="short-content").get_text(strip=True)
    link2 = container2.find("a")["href"]
    img2 = container2.find("img")["src"]
    data.append({
        "title2": title2,
        "link2": link2,
        "img2": img2
    })


res3 = requests.get("https://uzmovi.tv/fantastika/page/3")
soup3 = BeautifulSoup(res.text, "html.parser")
box3 = soup.find("div", class_="col-xs-12")
containers3 = box.find_all("div", class_="shortstory-in")
data3 = []
for container3 in containers3:
    title3 = container3.find("div", class_="short-content").get_text(strip=True)
    link3 = container3.find("a")["href"]
    img3 = container3.find("img")["src"]
    data.append({
        "title3": title3,
        "link3": link3,
        "img3": img3
    })


res4 = requests.get("https://uzmovi.tv/fantastika/page/4")
soup4 = BeautifulSoup(res.text, "html.parser")
box4 = soup.find("div", class_="col-xs-12")
containers4 = box.find_all("div", class_="shortstory-in")
data4 = []
for container4 in containers4:
    title4 = container4.find("div", class_="short-content").get_text(strip=True)
    link4 = container4.find("a")["href"]
    img4 = container4.find("img")["src"]
    data.append({
        "title4": title4,
        "link4": link4,
        "img4": img4
    })
with open("uzmovi.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)