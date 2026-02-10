# 크롤링 -> 데이터수집 파일 저장csv -> db저장 -> 그래프

# 작업계획
#알라딘 url : https://www.aladin.co.kr/home/welcome.aspx
#검색창 코드 : #SearchWord 
# 입력키워드 세븐틴
# 검색 코드 : #global_search > button
# 음반 코드 : #keyword_wrap > div.search_result_nav > ul > li:nth-child(9) > a
# 페이즈 구분 없는 스크롤 버튼 코드 : #btnListHtmlRequest
# 음반명 : #Search3_Result > div:nth-child(1) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(1) > a.bo3
# 음반 옵션 : #Search3_Result > div:nth-child(1) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(1) > span.ss_f_g2

# 할인 가격 : #Search3_Result > div:nth-child(1) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(3) > span.ss_p2
# 가수명 : #Search3_Result > div:nth-child(1) > table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul > li:nth-child(2) > a:nth-child(1)
# 출시일 : li.text
# 전체 : #Search3_Result
# 반복 : #Search3_Result > div:nth-child(1)

import pymysql
import matplotlib.pyplot as plt
import matplotlib as mpl
import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time
import re

driver = wd.Chrome()
time.sleep(1) #web드라이버에서 기다리는 코드 - 로딩시간
driver.get('https://www.aladin.co.kr/home/welcome.aspx')
time.sleep(1)
driver.find_element(By.CLASS_NAME, 'inputbox_new').send_keys('세븐틴')
driver.find_element(By.CSS_SELECTOR, '#global_search > button').click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, '#keyword_wrap > div.search_result_nav > ul > li:nth-child(9) > a').click()
time.sleep(10)


search = driver.find_element(By.CSS_SELECTOR, "#Search3_Result")
boxs = search.find_elements(By.CLASS_NAME,'ss_book_box')
time.sleep(5)

datas=[]

x = []
y = []

for box in boxs :
  ul = box.find_element(By.CSS_SELECTOR, 'table > tbody > tr > td:nth-child(3) > table > tbody > tr:nth-child(1) > td:nth-child(1) > div:nth-child(1) > ul')

  title = ul.find_element(By.CLASS_NAME, 'bo3').text
  x.append(title)
  option = ul.find_element(By.CLASS_NAME, 'ss_f_g2').text
  price = ul.find_element(By.CSS_SELECTOR, 'span.ss_p2 > em').text
  price = re.sub('[원",]', '', price)
  price = int(price)
  #print(price)
  y.append(price)
  # artist = ul.find_element(By.CSS_SELECTOR, 'li:nth-child(2) > a:nth-child(1)')
  # print(artist.text)
  # release = ul.find_element(By.CSS_SELECTOR, 'li:nth-child(2)').text

  datas.append([title, option, price])
print(datas)

# 파일 저장
df= pd.DataFrame(datas, columns=('제목', '옵션', '가격'))
df.to_csv('day08\\album_option.csv', encoding='utf-8-sig', index=False)

# DB에 데이터 넣기

df = pd.read_csv('day08/album_option.csv', encoding='utf-8-sig')

con = pymysql.connect(host='127.0.0.1', user='JYR',
                      password='1234', database='pythondb', charset='utf8')
cur = con.cursor()

cur.execute('drop table if exists album_info')
cur.execute('create table album_info(`title` varchar(255), `option` varchar(500),`price` int)')

insert_sql = "insert into album_info(`title`, `option`, `price`) values(%s, %s, %s)"

for i, row in df.iterrows():
  cur.execute(insert_sql,(row['제목'], row['옵션'], row['가격']))
print("저장완료")
con.commit()

# 그래프 가격에 대한 막대 그래프

#한글처리
font_name = mpl.font_manager.FontProperties(fname='c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font', family=font_name)

#막대그래프
# plt.figure(figsize=(16, 8))
plt.bar(x,y, color='orange')
plt.title('음반 가격 비교')
plt.xlabel('앨범명')
plt.ylabel('가격')
plt.xticks(rotation=45, ha='right', fontsize=10)
plt.subplots_adjust(bottom=0.50) 
plt.show()



