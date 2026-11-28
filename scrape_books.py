
import requests
from bs4 import BeautifulSoup
import time

адреса = "https://books.toscrape.com/"

time.sleep(1)

відповідь = requests.get(адреса)
відповідь.encoding = "utf-8"

сайт = BeautifulSoup(відповідь.text, "html.parser")

книжки = []

for книжка in сайт.find_all("article", class_="product_pod"):

    назва = книжка.h3.a["title"]

    ціна = книжка.find("p", class_="price_color").text
    ціна = float(ціна[1:])

    рейтинг = книжка.find("p", class_="star-rating")["class"][1]

    наявність = книжка.find("p", class_="instock").text.strip()

    книжки.append({
        "назва": назва,
        "ціна": ціна,
        "рейтинг": рейтинг,
        "наявність": наявність
    })


print("ВСІ КНИЖКИ")

for книжка in книжки:
    print("Назва:", книжка["назва"])
    print("Ціна:", книжка["ціна"])
    print("Рейтинг:", книжка["рейтинг"])
    print("Наявність:", книжка["наявність"])
    print("------------------------")


print("\n5 НАЙДЕШЕВШИХ КНИЖОК")

дешеві = sorted(книжки, key=lambda x: x["ціна"])

for книжка in дешеві[:5]:
    print(книжка["назва"], "-", книжка["ціна"])


кількість = 0

for книжка in книжки:
    if книжка["рейтинг"] == "Five":
        кількість += 1

print("\nКнижок з рейтингом 5:", кількість)
