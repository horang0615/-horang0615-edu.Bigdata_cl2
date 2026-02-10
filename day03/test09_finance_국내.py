import requests
from bs4 import BeautifulSoup

url = 'https://finance.naver.com/sise/'
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')

#print(soup)

# 인기검색정보 10개
#popularItemList

tody = soup.select_one('#popularItemList')
trs = tody.select('li')
datas = []

for i in trs:
  title = i.select_one('a').text
  curr_price = i.select_one('span').text
  updown = i.select_one('.blind').text
  # .class #id
  datas.append([title, curr_price, updown])
print(datas)



#==========================================

result = []
#popularItemList
#popularItemList > li ===> li가 여러개


for li in soup.select('#popularItemList > li'):
  #popularItemList > li:nth=child(1) > a
  name = li.select_one('a').text
  #print(name)

  #popularItemList > li:nth=child(1) > span
  change = li.select_one('span').text
  #print(change)
  updown_value = li.select_one('span.blind').text
  result.append([name, change, updown_value])
print(result)





  






