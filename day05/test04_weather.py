import requests
import pandas as pd
from bs4 import BeautifulSoup

req = requests.get('https://www.weather.go.kr/w/observation/land/city-obs.do')
soup = BeautifulSoup(req.content, 'html.parser')
#print(soup) 잘나와

# 지역, 현재기온, 습도를 추출하여 weather_1002.csv 파일로 내보내기

# 지역 #weather_table > tbody > tr:nth-child(1) > th > a
# 기온 #weather_table > tbody > tr:nth-child(1) > td:nth-child(6)
# 습도 #weather_table > tbody > tr:nth-child(1) > td:nth-child(11)

datas = []
tbody = soup.select_one('#weather_table > tbody')
# print(tbody) 잘나옴
for tr in tbody.select('tr'):
  th = tr.select('th')
  tds = tr.select('td')
  datas.append([th[0].text, tds[4].text, tds[-4].text])
print(datas)

#파일로 내보내기
df = pd.DataFrame(datas, columns=('지역', '현재기온', '습도'))
df.to_csv('day05\\weather_1002.csv', encoding='utf-8-sig', index=False)










# trs = tbody.select('tr')
# print(trs) 잘나옴

# weather = []
# for sky in trs:
#   loc = sky.select_one('th > a').string
#   tem = sky.select_one('td:nth-child(6)').string
#   hum = sky.select_one('td:nth-child(11)').string
#   # print(loc)
#   # print(tem)
#   # print(hum)
#   weather.append([loc, tem, hum])
# print(weather)

# df = pd.DataFrame(weather)
# print(df)
# df.to_csv('day05\\today_weather.csv', header=True)

