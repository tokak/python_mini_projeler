# Bir siteden başlık (h1) etiketlerini çeker

import requests
from bs4 import BeautifulSoup

url = "https://www.ntvspor.net"
html = requests.get(url).content

soup = BeautifulSoup(html, "html.parser")

for baslik in soup.find_all("h1"):
    print(baslik.text)
