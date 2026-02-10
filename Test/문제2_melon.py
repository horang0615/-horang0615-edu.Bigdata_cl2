# 작업계획
# url : https://www.melon.com/chart/index.htm
# 큰범주 #frm > div > table > tbody
# 작은범주 #lst50
# 순위 #lst50 > td:nth-child(2) > div > span.rank
# 제목 #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank01 > span > a
# 가수 #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank02 > a
# 앨범정보 #lst50 > td:nth-child(7) > div > div > div > a

import requests
from bs4 import BeautifulSoup
import pandas as pd

header = {'User-agent' : 'Mozilla/5.0'} #크롬쓰는걸 알림
req = requests.get('https://www.melon.com/chart/index.htm', headers=header) #헤더 설정함
soup = BeautifulSoup(req.content, 'html.parser')
# print(soup)
tbody = soup.select_one('#frm > div > table > tbody')
# print(tbody)
trs = tbody.select('#lst50')
# print(trs)

datas = []

for tr in trs:
  rank = tr.select_one('span.rank').text
  # print(rank)
  title = tr.select_one('div.ellipsis.rank01 > span > a').text
  # print(title)
  artist = tr.select_one('div.ellipsis.rank02 > a').text
  # print(artist)
  album = tr.select_one('td:nth-child(7) > div > div > div > a').text
  print(album)
  datas.append([rank, title, artist, album])
print(datas)

# csv

df = pd.DataFrame(datas, columns=('순위','제목', '가수', '앨범'))
df.to_csv('test\\melon.csv', encoding='utf-8-sig', index=False)
