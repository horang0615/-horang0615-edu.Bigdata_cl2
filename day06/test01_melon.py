#day06\\melon.csv 경로

from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time #기다려주는 시간 아래것도 기다리는 코드


driver = wd.Chrome()
driver.implicitly_wait(2) #web드라이버에서 기다리는 코드
driver.get('https://www.melon.com/chart/index.htm')
time.sleep(3)


#순위 #lst50 > td:nth-child(2) > div > span.rank
# 제목 #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank01 > span > a
# 가수 #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank02 > a
# 앨범 #lst50 > td:nth-child(7) > div > div > div > a
# 좋아요 #lst50 > td:nth-child(8) > div > button > span.cnt


#day06\\melon.csv 파일로 내보내기('순위', '제목', '가수', '앨범','좋아요 수')
#Xpath로 가지고 온것!!!!
tbody = driver.find_element(By.XPATH, '//*[@id="frm"]/div/table/tbody' )
#순위 1개당 tr로 묶어서 정보들이 정리되어 이어. select로 가지고 왔어.
trs = tbody.find_elements(By.TAG_NAME, 'tr')
print(trs)
datas=[]

for tr in trs:
  rank = tr.find_element(By.CLASS_NAME, 'rank').text
  title = tr.find_element(By.CLASS_NAME,'wrap_song_info').find_element(By.TAG_NAME, 'a').text
  # D위랑 같아 title = tr.find_element(By.CLASS_SELECTOR,'div.ellipsis.rank01').find_element(By.TAG_NAME, 'a').text
  # datas.append([rank,title]) 중간에 찍어볼수있어
  singer = tr.find_element(By.CSS_SELECTOR, 'div.ellipsis.rank02').find_element(By.TAG_NAME, 'a').text
  album = tr.find_element(By.CSS_SELECTOR, 'div.ellipsis.rank03').find_element(By.TAG_NAME, 'a').text
  like = tr.find_element(By.CLASS_NAME, 'cnt').text

  datas.append([rank,title,singer, album, like])
print(datas)

# #data\\melon/csv

# import pandas as pd
# df = pd.DataFrame(datas, columns=('순위', '제목', '가수', '앨범', '좋아요 수'))
# df.to_csv('day06\\melon.csv', encoding='utf-8-sig', index=False) #index는 없고, 있고 없고 차이가 잇나?