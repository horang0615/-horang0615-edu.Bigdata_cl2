import requests
from bs4 import BeautifulSoup

url = 'https://www.hollys.co.kr/store/korea/korStore2.do'
req = requests.get(url)
soup = BeautifulSoup(req.content, 'html.parser')
#print(soup)

#지역, 매장, 주소, 전화번호

# 전체 : #contents > div.content > fieldset > fieldset > div.tableType01
# 지역 : #contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr:nth-child(2) > td.noline.center_t
# 매장 : #contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr:nth-child(1) > td:nth-child(2) > a
# 주소 : #contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr:nth-child(1) > td:nth-child(4) > a
# 전화번호 : #contents > div.content > fieldset > fieldset > div.tableType01 > table > tbody > tr:nth-child(1) > td:nth-child(6)


tbody = soup.select_one('tbody')
#print(tbody)
trs = tbody.select('tr')
print(trs)
coffee_stores = []
for store in trs:
  store_td = store.select('td')
#지역
  store_sido = store_td[0].string
  store_name = store_td[1].string
  store_addr = store_td[3].string
  store_phone = store_td[-1].string
  coffee_stores.append([store_sido, store_name, store_addr, store_phone])

print(coffee_stores)




import pandas as pd
df = pd.DataFrame(coffee_stores, columns=('지역', '매장명', '주소', '전화번호'))
df.to_csv('day04\\hollys.csv', encoding = 'utf-8-sig', index=False)


# all_text = store.select('tr:nth-child')

# hollys = []

# for i in store : 
#    locals = i.select_one('td.noline.center_t').text
#    print(locals)
#   name = store.select_one('tr:nth-child(1) > td:nth-child(2) > a').text 
#   add = store.select_one('tr:nth-child(1) > td:nth-child(4) > a').text
#   num = store.select_one('tr:nth-child(1) > td:nth-child(6)')
#   hollys.append([locals, name, add, num])
# print(hollys)


#파일로 내보내기(hollys.cvs)