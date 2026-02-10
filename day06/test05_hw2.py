import requests
import pandas as pd
from bs4 import BeautifulSoup

req = requests.get('https://www.melon.com/search/album/index.htm?q=%EC%84%B8%EB%B8%90%ED%8B%B4&section=&searchGnbYn=Y&kkoSpl=N&kkoDpType=')
soup = BeautifulSoup(req.content, 'html.parser')
print(soup)