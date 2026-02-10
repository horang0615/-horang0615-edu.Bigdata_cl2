# https://www.hanatour.com/mma/smn/EX00000020
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time
import re
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import csv
import pymysql

# 제주도 > 호텔 검색 후
driver = wd.Chrome()
time.sleep(1)
driver.get('https://www.hanatour.com/mma/smn/EX00000020')
time.sleep(1)
driver.find_element(By.ID, 'input_keyword').send_keys('제주도')
driver.find_element(By.CLASS_NAME, 'btn_search').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="contents"]/div[2]/ul/li[3]/a').click()
time.sleep(1)

# 호텔이름, 별점, 가격
ul = driver.find_element(By.XPATH, '//*[@id="contents"]/div[3]/div[2]/div[2]/div[1]/ul')
lis = ul.find_elements(By.TAG_NAME, 'li')


datas = []
for li in lis:
  name = li.find_element(By.CSS_SELECTOR, 'div > div.txt_info > div.tit.eps2').text
  score = li.find_element(By.CLASS_NAME, 'rating').find_element(By.TAG_NAME, 'strong').text
  score = float(score)
  price = li.find_element(By.CLASS_NAME, 'price').find_element(By.TAG_NAME, 'strong').text
  price = re.sub(r'[^0-9]', '', price)
  datas.append([name, score, price])

# 1. 파일로 내보내기 ==> hanatour.cvs
df = pd.DataFrame(datas, columns=('호텔이름', '별점', '가격'))
df.to_csv('day07//hanatour.csv', encoding='utf-8-sig', index=False)

# 2. 별점에 대한 그래프
x = [i[0] for i in datas]
y = [i[1] for i in datas]

# 한글 처리
font_name = mpl.font_manager.FontProperties(fname = 'c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font', family=font_name)

# 막대 그래프
plt.figure(figsize=(16, 8))
plt.bar(x,y)
plt.title("호텔 별점")
plt.xlabel("호텔이름")
plt.ylabel("별점")
plt.xticks(rotation=45)
plt.show()

# 3. db 테이블 추가하기
con = pymysql.connect(host='127.0.0.1', user='lys',
                      password='1234', database='pythondb', charset='utf8')

# hanatour_table 생성
cur = con.cursor()
cur.execute('drop table if exists hanatour_table')
cur.execute('create table hanatour_table(name varchar(455), score double, price int)')

insert_sql = "insert into hanatour_table(`name`, `score`, `price`) values(%s,%s,%s)"

with open('day07//hanatour.csv', 'r', newline='',
          encoding='utf-8') as file:
  reader = csv.reader(file)
  next(reader)
  for row in reader:
    name = row[0]
    score = row[1]
    price = row[2]
    cur.execute(insert_sql, (name, score, price))

print("데이터 저장 완료")
con.commit()


# 4. 테이블에서 별점을 select해서 별점 별 파이그래프 그리기
# ex) (4점대 ~~%, 5점대 ~~%)
count_sql = "select truncate(score, 0), count(truncate(score,0)) from hanatour_table group by truncate(score,0)"
cur.execute(count_sql)
result = cur.fetchall()

x=[]
y=[]
for row in result:
  x.append(row[0])
  y.append(row[1])

con.commit()
con.close()

plt.pie(y, labels=x, autopct='%.1f%%')
plt.show()