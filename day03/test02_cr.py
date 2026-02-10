from bs4 import BeautifulSoup



html = """
    <html><body>
        <div id="meigen">
            <h1>위키북스 도서</h1>
            <ul class="items">
                <li>유니티 게임 이펙트 입문</li>
                <li>스위프트로 시작하는 아이폰 앱 개발 교과서</li>
                <li>모던 웹사이트 디자인의 정석</li>
            </ul>
        </div>
    </body></html>
"""

soup = BeautifulSoup(html, 'html.parser')
print(soup)
print("=============")

# html에서 위키북스 도서 추출
# 1. find 사용

h1 = soup.find('h1').text # 문자만 추출됨
print('h1 find >>', h1)

# 2.select 사용

h1 = soup.select_one('h1').string # 문자만 추출됨
print('h1 select_one >>', h1)

# h1 = soup.select('li').text # li가 여러개인데 text로 바꾸라고 하니가 오류가 남
# print('li select >>', li)

h1_1 = soup.select_one('div#meigen > h1').string # div 아래있는 h1을 찾아라 #id 는 # 클래스는 .
print(h1_1)

# li출력 

lis = soup.select('div > ul > li')
for i in lis:
  print(i.string)

lis = soup.select('div#meigen > ul.item > li')
for i in lis:
  print(i.string)

for i in lis: #**리스트나 튜플 같은 반복 가능한 객체(iterable)**를 순서대로 꺼내.
  #lis가 리스트이니까 <li> 태그들을 하나씩 변수 i에 담아 반복해.
  print(i.text)
  
  #반복할 때마다 i는 이런 값을 갖게 돼:
#li>유니티 게임 이펙트 입문</li>
#<li>스위프트로 시작하는 아이폰 앱 개발 교과서</li>
#<li>모던 웹사이트 디자인의 정석</li>






