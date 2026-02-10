# https://m.dhlottery.co.kr/gameResult.do?method=byWin

import requests
from bs4 import BeautifulSoup

#get 뒤에 원하는 url
req = requests.get('https://m.dhlottery.co.kr/gameResult.do?method=byWin')
soup = BeautifulSoup(req.text, 'html.parser')
#print(soup)

print ("============find_all========================================")


ballNum = soup.find_all('span', class_ ='ball') # ball 클래스에 숫자가 물려있어
#container > div > div.bx_lotto_winnum > span:nth-child(1)

print ("============select==========================================")

ballNum = soup.select('#container > div > div.bx_lotto_winnum> span.ball')
for i in ballNum:
  print(i.get_text(), end = '\t')





