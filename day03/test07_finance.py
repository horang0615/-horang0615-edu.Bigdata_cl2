import requests
from bs4 import BeautifulSoup

url = 'https://finance.naver.com/marketindex/'
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')


#중국 환율 #exchangeList > li.on > a.head.cny > h3 
#유럽 환율 #exchangeList > li.on > a.head.eur > h3
#일본 환율 #exchangeList > li.on > a.head.jpy > h3
#미국 환율 #exchangeList > li.on > a.head.usd > h3

# 중국 #exchangeList > li.on > a.head.cny > div
# 유럽 #exchangeList > li.on > a.head.eur > div
# 일본 #exchangeList > li.on > a.head.jpy > div
# 미국 #exchangeList > li.on > a.head.usd > div
# li 여러개

result = []
for i in soup.select('ul#exchangeList> li'): # i 는 각각의 li
  #exchangeList > li:nth-child(4) > a.head.cny > h3
   name = i.select_one('a.head > h3.h_lst').text
  #exchangeList > li.on > a.head.cny > div > span.value
   value = i.select_one('div.head_info > span.value').text
   change = i.select_one('div.head_info > span.change').text
   blind = i.select_one('div.head_info > span.blind').text
   result.append([name, value, change, blind])

print(result)

