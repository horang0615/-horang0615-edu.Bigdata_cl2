import pymysql
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time #기다려주는 시간 아래것도 기다리는 코드
import re


# pip install pymysql 아래의 명령창에!!!!!!!!!!!!! 넣어서 설치해야해

dbURL = "127.0.0.1"
dbPort = 3306
dbUser = "JYR"
dbPass = "1234"

# con
con = pymysql.connect(host=dbURL, port=dbPort, user=dbUser,
                      password=dbPass, database='pythondb', charset ='utf8')

# 처리할 cursor
cur = con.cursor()

#sql 문

#`` 으로 묶으니 들어감
insert_sql = "insert into melon_table(`rank`, `title`, `singer`, `album`, `likes`) values(%s,%s,%s,%s,%s)"
#테이블을 크리에이트벤치로 만들수 있어



############################


driver = wd.Chrome()
driver.implicitly_wait(2) #web드라이버에서 기다리는 코드
driver.get('https://www.melon.com/chart/index.htm')
time.sleep(3)

tbody = driver.find_element(By.XPATH, '//*[@id="frm"]/div/table/tbody' )
trs = tbody.find_elements(By.TAG_NAME, 'tr')
datas=[]

for tr in trs:
  ranks = tr.find_element(By.CLASS_NAME, 'rank').text
  ranks = int(ranks)
  title = tr.find_element(By.CLASS_NAME,'wrap_song_info').find_element(By.TAG_NAME, 'a').text
  singer = tr.find_element(By.CSS_SELECTOR, 'div.ellipsis.rank02').find_element(By.TAG_NAME, 'a').text
  album = tr.find_element(By.CSS_SELECTOR, 'div.ellipsis.rank03').find_element(By.TAG_NAME, 'a').text
  likes = tr.find_element(By.CLASS_NAME, 'cnt').text # 29,903
  likes = int(re.sub(',', '',likes)) # 29903
  #sub는 빼라 -> 쉼표를, 공백으로, 라이크에서

  #프리페이스테이트먼트로 값넣는 상태
  cur.execute(insert_sql,(ranks, title, singer, album, likes))
print("저장완료")
con.commit()
con.close()
