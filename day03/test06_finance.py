# https://finance.naver.com/marketindex/

import requests
from bs4 import BeautifulSoup

#get 뒤에 원하는 url
res = requests.get('https://finance.naver.com/marketindex/')

soup = BeautifulSoup(res.content, 'html.parser')

#exchangeList > li.on ? a.head.usd

txt = soup.select_one('#exchangeList> li.on > a.head.usd > div')
print(txt)
print('value >>', txt.select('span')[0].string)
print('value1 >>', txt.select('span')[3].string)

print('value2 >>', txt.select('span')[4].string)  # span의 4번째 인덱스


print("=============================")

#exchangeList > li:nth-child(1) > a.head.usd > div > span.value

#value = soup.select_one('#exchangeList > li:nth-child(1) > a.head.usd > div > span.value')
value = soup.select_one('#exchangeList > li > a.head.usd > div > span.value') 
print(value.text)

# //*[@id="exchangeList"]/li[1]/a[1]/div/span[4]
