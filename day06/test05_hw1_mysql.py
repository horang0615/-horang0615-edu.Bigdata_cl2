import pymysql
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time
import re



dbURL = "127.0.0.1"
dbPort = 3306
dbUser = "JYR"
dbPass = "1234"

# con
con = pymysql.connect(host=dbURL, port=dbPort, user=dbUser,
                      password=dbPass, database='pythondb', charset ='utf8')

cur = con.cursor()

insert_sql = "insert into melon_hw(`title`, `singer`, `release`, `song`) values(%s,%s,%s,%s)"

##################

driver = wd.Chrome()
driver.implicitly_wait(2) #web드라이버에서 기다리는 코드
driver.get('https://www.melon.com/search/album/index.htm?q=%EC%84%B8%EB%B8%90%ED%8B%B4&section=&searchGnbYn=Y&kkoSpl=N&kkoDpType=')
time.sleep(3)

tbody = driver.find_element(By.XPATH, '//*[@id="frm"]/div/ul')
lis = tbody.find_elements(By.TAG_NAME, 'li')

datas=[]

for li in lis:
  title = li.find_element(By.CLASS_NAME, 'atist_info').find_element(By.TAG_NAME, 'a').text
  # singer = li.find_element(By.CLASS_NAME, 'atistname').find_element(By.TAG_NAME, 'b').text
  singer = li.find_element(By.XPATH, '//*[@id="frm"]/div/ul/li[1]/div/div/dl/dd[1]/div/a').text
  release = li.find_element(By.CLASS_NAME, 'cnt_view').text
  song = li.find_element(By.CLASS_NAME, 'songname12').text

  cur.execute(insert_sql,(title, singer, release, song))
print("저장완료")
con.commit()
con.close()
