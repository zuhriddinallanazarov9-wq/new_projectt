import requests
from bs4 import BeautifulSoup
import json



res = requests.get("http://asilmedia.org/xfsearch/genre/%D0%BA%D0%BE%D0%BC%D0%B5%D0%B4%D0%B8%D1%8F/")
soup = BeautifulSoup(res.text, "html.parser")
box = soup.find("div", class_="main-side flx-fx")
containers = box.find_all("div", class_="poster")
data = []
for container in containers:
    title = container.find("h2", class_="title is-6 txt-ellipsis mb-2").get_text(strip=True)
    link = container.find("a")["href"]
    data.append({
        "title": title,
        "link": link
    })

res2 = requests.get("http://asilmedia.org/xfsearch/genre/%D0%BA%D0%BE%D0%BC%D0%B5%D0%B4%D0%B8%D1%8F/page/2/")
soup2 = BeautifulSoup(res.text, "html.parser")
box2 = soup.find("div", class_="main-side flx-fx")
containers2 = box.find_all("div", class_="poster")
for container2 in containers2:
    title2 = container2.find("h2", class_="title is-6 txt-ellipsis mb-2").get_text(strip=True)
    link2 = container2.find("a")["href"]
    data.append({
        "title2": title2,
        "link2": link2
    })

res3 = requests.get("http://asilmedia.org/xfsearch/genre/%D0%BA%D0%BE%D0%BC%D0%B5%D0%B4%D0%B8%D1%8F/page/3/")
soup3 = BeautifulSoup(res.text, "html.parser")
box3 = soup.find("div", class_="main-side flx-fx")
containers3 = box.find_all("div", class_="poster")
for container3 in containers3:
    title3 = container3.find("h2", class_="title is-6 txt-ellipsis mb-2").get_text(strip=True)
    link3 = container3.find("a")["href"]
    data.append({
        "title3": title3,
        "link3": link3
    })

res4 = requests.get("http://asilmedia.org/xfsearch/genre/%D0%BA%D0%BE%D0%BC%D0%B5%D0%B4%D0%B8%D1%8F/page/4/")
soup4 = BeautifulSoup(res.text, "html.parser")
box4 = soup.find("div", class_="main-side flx-fx")
containers4 = box.find_all("div", class_="poster")
for container4 in containers4:
    title4 = container4.find("h2", class_="title is-6 txt-ellipsis mb-2").get_text(strip=True)
    link4 = container4.find("a")["href"]
    data.append({
        "title4": title4,
        "link4": link4
    })
with open("asilmedia.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)





