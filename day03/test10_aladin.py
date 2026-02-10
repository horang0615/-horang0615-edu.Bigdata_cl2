import requests
from bs4 import BeautifulSoup

bookUrl = 'https://www.aladin.co.kr/shop/wbrowse.aspx?CID=351' 

#content든 text든 괜찮아

# [책제목, 저자, 가격] 가져오기

# 전체 #body > div.browse-wrap > div.browse-right > div:nth-child(9) > ul
# 클래스명은 .b-booklist
#제목 body > div.browse-wrap > div.browse-right > div:nth-child(9) > ul > li:nth-child(1) > div.b-text > h4 > a
#저자 body > div.browse-wrap > div.browse-right > div:nth-child(9) > ul > li:nth-child(1) > div.b-text > div.b-author
#가격 body > div.browse-wrap > div.browse-right > div:nth-child(9) > ul > li:nth-child(1) > div.b-text > div.b-price > strong


htmlObject = requests.get(bookUrl)
bsObject = BeautifulSoup(htmlObject.content, 'html.parser')

item = bsObject.select('ul.b-booklist')[0]
all_text = item.select('div.b-text')
books = []

for book in all_text : 

  author = book.select_one('div.b-author').text
  price = book.select_one('div.b-price > strong').text 
  title = book.select_one('h4 > a').text
  books.append([author, price, title])
print(books)

# result = []
# for li in soup.select('.b-booklist'):
#   name = li.select_one('a').text
#   #print(name)
#   author = li.select_one('.b-author').text
#   #print(author) 
#   price = li.select_one('strong').text
#   #print(price)
#   result.append([name, author, price])
# print(result)
