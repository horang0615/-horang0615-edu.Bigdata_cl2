# day06//naver_movie.csv 읽어서
# naver_movie 테이블 생성
# 생성한 테이블에 데이터 넣기(for문 사용)

import pymysql
import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time

df = pd.read_csv('day06/boxof.csv', encoding='utf-8-sig')

con = pymysql.connect(host='127.0.0.1', user='JYR',
                      password='1234', database='pythondb', charset='utf8')
cur = con.cursor() #db 연결했어. cursor는 명령어를 실행할 수 잇는 커서 객체 생성

cur.execute('drop table if exists movie_table')
cur.execute('create table movie_table(`rank` varchar(45), `title` varchar(255), `score` float, `total` varchar(255))')

#쿼리 생성

insert_sql = "insert into movie_table(`rank`, `title`, `score`, `total`) values(%s, %s, %s, %s)"


########################


driver = wd.Chrome()
driver.implicitly_wait(3) 
driver.get('https://m.entertain.naver.com/movie') 
time.sleep(3)


driver.find_element(By.CLASS_NAME,'Home_button_tab__ku0ce').click() # 박스오피스 클릭
time.sleep(3) #driver.implicitly_wait(3)  
driver.find_element(By.CLASS_NAME,'Home_button_group_more__-kCiW').click() # 더보기 클릭
time.sleep(5)

ol = driver.find_element(By.CLASS_NAME, 'Home_section_ranking_list__nlebp')
lis = ol.find_elements(By.TAG_NAME, 'li')


datas=[]

x = []
y = []

for div in lis:
  rank = div.find_element(By.CLASS_NAME, 'Home_rank__-0JsA').find_element(By.TAG_NAME, 'span').text
  title = div.find_element(By.CLASS_NAME, 'Home_title__p5PQs').text
  score = div.find_element(By.CLASS_NAME, 'Home_star__yoOLH').find_element(By.TAG_NAME, 'span').text
  score = float(score)
  total = div.find_element(By.CLASS_NAME, 'Home_count__R\+hm8').text
 

  cur.execute(insert_sql,(rank, title, score, total))
print("저장완료")
con.commit()
con.close()