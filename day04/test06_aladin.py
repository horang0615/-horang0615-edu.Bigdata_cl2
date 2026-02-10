# https://www.aladin.co.kr/shop/common/wbest.aspx

import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://www.aladin.co.kr/shop/common/wbest.aspx'
req = requests.get(url)
soup = BeautifulSoup(req.text, 'html.parser')
#print(soup)

#안나와!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# tbody = soup.select('#Myform > div:nth-child(3) > table > tbody > tr > td:nth-child(3) > table > tbody')
# print(tbody)



book_box = soup.select('div.ss_book_box')
#print(book_box)
books= []

for book in book_box:
  book_lis = book.select('div.ss_book_list > ul > li')
  title = book.select_one('a.bo3').text #select는 여러개라서 text 못가져와
 # print(title) 잘나와
  price = book_lis[3].select_one('span').text + '원'
  print(price)
  author = book_lis[2].select_one('a') 
  if author != None :
    author = author.text
  else : author = '미상'
 # print(author)
#   books.append([title, author, price])
# print(book_box)
  books.append([title, author, price])
print(books)

#알라딘의 주간 베스트 출력
# 제목, 저자, 가격

# 전체 : #Myform > div:nth-child(3) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul
# 제목 : #Myform > div:nth-child(3) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(2) > a
# 저자 : #Myform > div:nth-child(4) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(3) > a:nth-child(1)
# 가격 : #Myform > div:nth-child(3) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(4) > span.ss_p2 > em

# req = requests.get('https://www.aladin.co.kr/shop/common/wbest.aspx')
# soup = BeautifulSoup(req.content, 'html.parser')

# # tbody = soup.select('#Myform > div:nth-child(3) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul')
# # print(tbody)

# books = soup.select('.ss_book_box')
# #print(books)
# trs = books.select('li')
# print(trs)


# 파일 내보내기(week_best.csv)

import pandas as pd
df = pd.DataFrame(books, columns=('제목', '저자', '가격'))
df.to_csv('day04\\aladin_weekbest.csv', encoding = 'utf-8-sig', index=False)
