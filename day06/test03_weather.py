import requests
import pandas as pd
from bs4 import BeautifulSoup

req = requests.get('https://www.weather.go.kr/w/observation/land/city-obs.do')
soup = BeautifulSoup(req.content, 'html.parser')
# day06\\weaher_1015.csv ==> 지역, 현재기온, 습도

#테이블 #weather_table
#지역 #weather_table > tbody > tr:nth-child(14) > th > a
#기온 #weather_table > tbody > tr:nth-child(14) > td:nth-child(6)
#weather_table > tbody > tr:nth-child(1) > td:nth-child(6)
#습도 #weather_table > tbody > tr:nth-child(14) > td:nth-child(11)

datas = []
tbody = soup.select_one('#weather_table > tbody')
# print(tbody) 잘 나와
for tr in tbody.select('tr'):
  th = tr.select('th')
  tds = tr.select('td')
# print(tds) 잘 나와
  datas.append([th[0].text, tds[4].text, tds[-4].text])
  #코드로 카운팅, 칸으로 센거 아님. 
print(datas)
df = pd.DataFrame(datas, columns=('지역', '현재기온', '습도'))
df.to_csv('day06\\weather_1015.csv', encoding='utf-8-sig', index=False)
