import requests
from bs4 import BeautifulSoup

#get 뒤에 원하는 url
url = 'https://finance.naver.com/item/main.naver?code=252670'
req = requests.get(url)
soup = BeautifulSoup(req.text, 'html.parser')

#########################
# 252670    251340
# [['KODEX 200선물인버스2X', 1,060'], ['KODEX 코스닥150선물인버스', '3,232']]
result = []
code = [252670, 251340]
for i in code: # 돌리고 싶은건 for문 안으로 넣어야해
  #url = 'https://finance.naver.com/item/main.naver?code=' + i int로 인지해서 오류나
  url = 'https://finance.naver.com/item/main.naver?code=' + str(i)
  req = requests.get(url)
  soup = BeautifulSoup(req.text, 'html.parser')
  kodex=soup.select_one('#middle > div.h_company > div.wrap_company > h2 > a').string
  today = soup.select_one('div > p.no_today')
  # #print(today)
  today_value = today.select_one('span.blind').text
  result.append([kodex, today_value])

print(result)


