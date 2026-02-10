import requests
from bs4 import BeautifulSoup

header = {'User-agent' : 'Mozilla/5.0'} #크롬쓰는걸 알림
req = requests.get('https://www.melon.com/chart/index.htm', headers=header) #헤더 설정함


#순위, 곡정보, 앨범 출력
soup = BeautifulSoup(req.content, 'html.parser')
#print(soup) #파싱된 코드가 보이지 않아 https://www.melon.com/robots.txt 들어가보니가 구글만 허용되어있어 내가 크롬을 쓰고 있다는걸 알려야해

#전체 #frm > div > table > tbody
#순위 #lst50 > td:nth-child(2) > div > span.rank
#곡정보 #lst50 > td:nth-child(6) > div > div.ellipsis.rank01 > span > a
#앨범 #lst50 > td:nth-child(7) > div > div.ellipsis.rank02 > span > a


tbody = soup.select_one('#frm > div > table > tbody')
#print(tbody)
trs = tbody.select('tr#lst50')

  
datas = []
for tr in trs:
  rank = tr.select_one('span.rank').string
  #print(rank)

  #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank01 > span > a
  title = tr.select_one('div.ellipsis.rank01 > span > a').string
  # print(title)
  #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank02 > a
  singer = tr.select_one('div.ellipsis.rank02 > span > a').text
  #print(singer)
  #lst50 > td:nth-child(7) > div > div > div > a
  album = tr.select_one('div.rank03 > a').get_text()
  #print(album)
  datas.append([rank, title, singer, album])
print(datas)

#파일로 내 보내기

import pandas as pd
df = pd.DataFrame(datas, columns =('순위', '제목', '가수','앨범'))
df.to_csv('day04\\melon.csv', encoding='utf-8-sig', index=False)

