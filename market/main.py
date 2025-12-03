import requests
from bs4 import BeautifulSoup
import json



res = requests.get("https://market.yandex.uz/catalog--tovary-dlia-doma/54422/list?generalContext=&hid=90666&rs=eJwz8vjE6MrBILDwEKsEg8KqI6waq4F4LxAfAeIrQHwLiHdO-smk8fTALWaNnTvbWTXOnmbVeNbNo_EciN-_esCscWBlKwsAJTceuQ%2C%2C")
soup = BeautifulSoup(res.text, "html.parser")
box = soup.find("div", class_="_2HcxT")
containers = box.find_all("div", class_="_2rw4E _2O5qi")
data = []
for container in containers:
    title = container.find("div", class_="_1ENFO").get_text()
    link = "https://market.yandex.uz" + container.find("a")["href"]
    img = container.find("img")["src"]
    data.append({
        "title": title,
        "link": link,
        "img": img
    })
with open("market.json", "w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)
