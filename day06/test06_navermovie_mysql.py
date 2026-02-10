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
print(df)

con = pymysql.connect(host='127.0.0.1', user='JYR',
                      password='1234', database='pythondb', charset='utf8')
cur = con.cursor() #db 연결했어. cursor는 명령어를 실행할 수 잇는 커서 객체 생성

cur.execute('drop table if exists movie_table1')
cur.execute('create table movie_table1(`rank` varchar(45), `title` varchar(255), `score` float, `total` varchar(255))')

#쿼리 생성

insert_sql = "insert into movie_table1(`rank`, `title`, `score`, `total`) values(%s, %s, %s, %s)"


########################
for i, row in df.iterrows() :
  cur.execute(insert_sql,(row['순위'], row['제목'], row['별점'], row['총 관객']))
print("저장완료")
con.commit()
con.close()