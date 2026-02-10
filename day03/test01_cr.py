# 분석하기 위해서는 라이브러리 필요
# 이걸로 분석할거래. 아나콘다에 C -> 사용자 -> 아나콘다3 -> Lib 라이브러리 -> site-packages -> bs4
#C:\Users\it\anaconda3\Lib\site-packages\bs4
from bs4 import BeautifulSoup




html = """
  <html><body>
    <h1>스크레이핑이란?</h1>
    <p>웹 페이지를 분석하는 것</p>
    <p>원하는 부분을 추출하는 것</p>
  </body></html>
"""

soup = BeautifulSoup(html, 'html.parser')
print(soup)
print("=============")

# 이미 파싱되어서 가지고 올수있어
h1 = soup.html.body.h1
print('h1>>', h1)

print("=============")

#p가 2개인데 1개만 나와 
p = soup.html.body.p
print('p>>', p)

print("=============")
p1 = p.next_s
p1 = p.next_sibling.next_sibling #다음 형제 노드을 찾는 것?
print('p1 >>' , p1)

print("=============")
h1 = soup.find('h1')
print('h1 find >>', h1)

print("=============")
p = soup.find('p')
print('p find >>', p)

print("=============")
p_list = soup.findAll('p') # result set을 반환함
print('p_list findAll >>' , p_list)

print("=============")
p_list = soup.find_all('p') # result set을 반환함
print('p_list find_all >>' , p_list)

print("======select=======")
h1 = soup.select_one('h1') 
print('h1 select_one >>' , h1)

print("======select=======")
p = soup.select_one('p') 
print('p select_one >>' , p)

print("======select=======")
p = soup.select_one('p') 
print('p_list select >>' , p_list)

print("======문자만 출력======")

print(h1.text)
print(h1.getText())
print(h1.string)
print(h1.get_text())

print(p.text)
print(p.getText())
print(p.string)
print(p.get_text())

#print(p_list.text) 안돼
print(p_list[1].text) #이미 객체라서 1처럼 지정해와야해
print(p_list[1].getText())
print(p_list[1].string)
print(p_list[1].get_text())




