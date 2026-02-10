# https://www.hanatour.com/

# 검색창
# 서치
# 호텔버튼
# 큰범주
# 작은범주
# 호텔명
# 별점
# 가격

import pymysql
import pandas as pd
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import matplotlib.pyplot as plt
import matplotlib as mpl
import time
import re

driver = wd.Chrome()
time.sleep(1)
driver.get('https://www.hanatour.com/')
time.sleep(2)
driver.find_element(By.ID, 'input_keyword').send_keys('제주도')
time.sleep(2)
driver.find_element(By.CLASS_NAME, 'btn_search').click()
time.sleep(2)
driver.find_element(By.CSS_SELECTOR, '#contents > div.js_tabs > ul > li:nth-child(3)').click()
time.sleep(4)

hana = driver.find_element(By.CLASS_NAME, 'prod_list')
lis = hana.find_elements(By.TAG_NAME, 'li')
# print(lis)

datas = []

for div in lis :
  name = div.find_element(By.CSS_SELECTOR,'div.tit.eps2 > strong').text
  #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.tit.eps2 > strong
  score = div.find_element(By.CSS_SELECTOR ,'div.rating > strong').text
  score = float(score)
  #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.rating > strong
  price = div.find_element(By.CSS_SELECTOR ,'div.price > div > div > strong').text
  #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(2) > div > div.txt_info > div.price > div > div > strong
  price = re.sub('[",]', '', price)
  price = int(price)
  feedback = div.find_element(By.CSS_SELECTOR, 'div.rating > span').text
  #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.rating > span
  feedback = re.sub('[()]', '', feedback)
  # print(feedback)
  datas.append([name, score, price])
print(datas)

import pymysql

dbURL = "127.0.0.1"
dbPort = 3306
dbUser = "JYR"
dbPass = "1234"

# con
con = pymysql.connect(host=dbURL, port=dbPort, user=dbUser,
                      password=dbPass, database='pythondb', charset ='utf8')

cur = con.cursor()
cur.execute('drop table if exists hanahotel')
cur.execute('create table hanahotel(`name` varchar(255), `score` float, `price` int)')

# insert 쿼리
insert_sql = "insert into hanahotel(`name`, `score`, `price`) values(%s, %s, %s)"

for row in datas:
    cur.execute(insert_sql, (row[0], row[1], row[2]))
con.commit()
print("저장완료")
cur.close()
con.close()


# 별점 추출 후 그래프

x =[i[0] for i in datas]
y =[i[1] for i in datas]

# 한글처리
font_name = mpl.font_manager.FontProperties(fname='c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font', family=font_name)

#막대그래프

# plt.figure(figsize=(16, 8))
plt.bar(x,y, color='orange')
plt.title('제주호텔 비교')
plt.xlabel('호텔명')
plt.ylabel('별수')
plt.xticks(rotation=45, ha='right', fontsize=10)
plt.subplots_adjust(bottom=0.25) 
plt.show()

plt.figure(figsize=(10,10))
plt.pie(y, labels=x, autopct='%.1f%%', startangle=140)
plt.title('호텔 별점 비율')
plt.show()

