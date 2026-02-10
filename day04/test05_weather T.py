import requests
from bs4 import BeautifulSoup

req = requests.get('https://www.weather.go.kr/w/observation/land/city-obs.do')
soup = BeautifulSoup(req.content, 'html.parser')
#print(soup)

# 지역, 기온, 습도 출력
 #전체 #weather_table > tbody
 # 지역 #weather_table > tbody > tr:nth-child(3) > th > a
 # 기온 #weather_table > tbody > tr:nth-child(3) > td:nth-child(6)
 # 습도 #weather_table > tbody > tr:nth-child(1) > td:nth-child(10)

datas = []
tbody = soup.select_one('#weather_table >tbody')
for tr in tbody.select('tr'):
  th = tr.select('th')
  tds = tr.select('td')
  datas.append([th[0].text, tds[4].text, tds[-4].text])

print(datas)

import pandas as pd
df = pd.DataFrame(datas, columns=('지역', '온도', '습도'))
df.to_csv('day04\\weather2.csv', encoding = 'utf-8-sig', index=False)
  

# #print(tbody)
# trs = tbody.select('tr')
# #print(trs)

# weather = []
# for sky in trs:
#   loc = sky.select_one('th > a').string
#   tem = sky.select_one('td:nth-child(6)').string
#   hum = sky.select_one('td:nth-child(10)').string
#   #print(hum)
#   weather.append([loc, tem, hum])
# print(weather)


# # 파일로 내보내기 (weather.csv)

#  import pandas as pd
# df = pd.DataFrame(weather, columns=('지역', '온도', '습도'))
# df.to_csv('day04\\weather.csv', encoding = 'utf-8-sig', index=False)
