from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time
import re
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl
import csv
import pymysql

# [1] MySQL 연결 및 커서 반환
def connect_db():
  con = pymysql.connect(
    host="127.0.0.1", 
    port=3306,
    user="lys", 
    password="1234",
    database='pythondb', 
    charset='utf8')
  cur = con.cursor()
  return con, cur


# [2] 하나투어에서 (제주도 > 호텔) 검색 후 (호텔이름, 별점, 가격) 데이터 불러오기
def fetch_jejuHotel_data():
  driver = wd.Chrome()
  time.sleep(1)
  driver.get('https://www.hanatour.com/mma/smn/EX00000020')
  time.sleep(1)
  driver.find_element(By.ID, 'input_keyword').send_keys('제주도')
  driver.find_element(By.CLASS_NAME, 'btn_search').click()
  time.sleep(1)
  driver.find_element(By.XPATH, '//*[@id="contents"]/div[2]/ul/li[3]/a').click()
  time.sleep(1)

  ul = driver.find_element(By.XPATH, '//*[@id="contents"]/div[3]/div[2]/div[2]/div[1]/ul')
  lis = ul.find_elements(By.TAG_NAME, 'li')

  result = []
  for li in lis:
    name = li.find_element(By.CSS_SELECTOR, 'div > div.txt_info > div.tit.eps2').text
    score = li.find_element(By.CLASS_NAME, 'rating').find_element(By.TAG_NAME, 'strong').text
    score = float(score)
    price = li.find_element(By.CLASS_NAME, 'price').find_element(By.TAG_NAME, 'strong').text
    price = re.sub(r'[^0-9]', '', price)
    result.append({
      "name": name,
      "score": score,
      "price": price
    })

  driver.quit()
  return result


# [3] 크롤링한 데이터를 MySQL DB에 저장
def save_to_db(cur, con, data):
  cur.execute('drop table if exists hanatour_table')
  cur.execute('create table hanatour_table(name varchar(455), score double, price int)')

  insert_sql = "insert into hanatour_table(`name`, `score`, `price`) values(%s,%s,%s)"

  for item in data:
    cur.execute(insert_sql, (
      item["name"], item["score"], item["price"]
    ))
  con.commit()

# [4] 호텔 별점 그래프(막대그래프, 파이그래프)
def visualize(data):
  font_name = mpl.font_manager.FontProperties(fname = 'c:/Windows/fonts/malgun.ttf').get_name()
  mpl.rc('font', family=font_name)

  x = [i["name"] for i in data]
  y = [i["score"] for i in data]

  plt.figure(figsize=(16,8))
  plt.bar(x,y)
  plt.title("호텔 별점 그래프")
  plt.xlabel("호텔 이름")
  plt.ylabel("별점")
  plt.xticks(rotation=45)
  plt.show()


# [5] 메인 실행
def main():
  con, cur = connect_db()
  print("DB 연결 성공")

  data = fetch_jejuHotel_data()
  print(f"데이터 {len(data)}건 크롤링 완료")

  save_to_db(cur, con, data)
  print("DB 저장 완료")

  visualize(data)
  print("호텔 별점 그래프(막대그래프) 생성")

  con.close()
  print("DB 연결 종료")

main()










