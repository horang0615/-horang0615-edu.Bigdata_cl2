from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time


driver = wd.Chrome()
driver.implicitly_wait(2)
driver.get('https://www.melon.com/chart/index.htm') # 열림
time.sleep(3)

# //*[@id="frm"]/div/table/tbody
tbody = driver.find_element(By.XPATH, '//*[@id="frm"]/div/table/tbody')
trs = tbody.find_elements(By.TAG_NAME, 'tr')

datas=[]

for tr in trs:
  rank = tr.find_element(By.CLASS_NAME, 'rank').text
  #lst50 > td:nth-child(6) > div > div
  title = tr.find_element(By.CLASS_NAME, 'wrap_song_info').find_element(By.TAG_NAME,'a').text
  #lst50 > td:nth-child(6) > div > div > div.ellipsis.rank02 > a:nth-child(1)
  singer = tr.find_element(By.CSS_SELECTOR, 'div.ellipsis.rank02').find_element(By.TAG_NAME,'a').text
  #album #lst50 > td:nth-child(7) > div
  #lst50 > td:nth-child(7) > div > div > div
  album = tr.find_element(By.CSS_SELECTOR,'div.elilpsis.rank03').find_element(By.TAG_NAME,'a').text

  like = tr.find_element(By.CLASS_NAME, 'cnt').text
  #like #lst50 > td:nth-child(8) > div > button > span.cnt
  print(like)
  datas.append([rank, title, singer, album, like])

  #melon_se.csv
import pandas as pd
df = pd.DataFrame(datas, columns=('순위','제목','가수','앨범','좋아요 수'))
df.to_csv('day05\\melon_se.csv', encoding='utf-8-sig', index=False)