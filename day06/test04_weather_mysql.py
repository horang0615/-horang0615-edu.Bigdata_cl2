import pymysql
import requests
import pandas as pd
from bs4 import BeautifulSoup

dbURL = "127.0.0.1"
dbPort = 3306
dbUser = "JYR"
dbPass = "1234"

# con
con = pymysql.connect(host=dbURL, port=dbPort, user=dbUser,
                      password=dbPass, database='pythondb', charset ='utf8')

# cursor

cur = con.cursor()

insert_sql = "insert into weather1015(`local`, `temp`, `hum`) values(%s,%s,%s)"

req = requests.get('https://www.weather.go.kr/w/observation/land/city-obs.do')
soup = BeautifulSoup(req.content, 'html.parser')

datas = []
tbody = soup.select_one('#weather_table > tbody')
# print(tbody) 잘 나와
for tr in tbody.select('tr'):
  th = tr.select('th')
  tds = tr.select('td')
# print(tds) 잘 나와
  datas.append([th[0].text, tds[4].text, tds[-4].text])

  cur.execute (insert_sql, (th[0].text, tds[4].text, tds[-4].text))
print("저장완료")
con.commit()
con.close()