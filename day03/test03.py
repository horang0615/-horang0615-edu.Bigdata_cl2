import requests
from bs4 import BeautifulSoup

#get 뒤에 원하는 url
url = 'https://finance.naver.com/item/main.naver?code=252670'
#req = requests.get('https://finance.naver.com/item/main.naver?code=252670')
req = requests.get(url)
soup = BeautifulSoup(req.text, 'html.parser')
#print(soup)

# 링크 들어가서 오른쪽 -> 검사하면 모든 코드가 나와
# 링크에 koedex~~ 콘솔 상태로 클릭해서 코드를 따서 복사,

#middle > div.h_company > div.wrap_company > h2 > a 위치값 알아옴

# 문자 출력해줘


print(soup.select_one('#middle > div.h_company > div.wrap_company > h2 > a').string)


###div > p.no_today

today = soup.select_one('div > p.no_today')
#print(today)

today_value = today.select_one('span.blind')
print(today_value.text)
