from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time

driver = wd.Chrome()
driver.implicitly_wait(2) #web드라이버에서 기다리는 코드
driver.get('https://www.melon.com/search/album/index.htm?q=%EC%84%B8%EB%B8%90%ED%8B%B4&section=&searchGnbYn=Y&kkoSpl=N&kkoDpType=')
time.sleep(3)



# 타이틀 #frm > div > ul > li:nth-child(1) > div > div > dl > dt > a
# 가수 #frm > div > ul > li:nth-child(1) > div > div > dl > dd.atistname > div > a
# 출시일 #frm > div > ul > li:nth-child(1) > div > div > dl > dd.wrap_btn > span.cnt_view
# 전체 #frm > div > ul
# 앨범 #frm_defaultList > div > table > tbody > tr:nth-child(1) > td:nth-child(5) > div > div > a


tbody = driver.find_element(By.XPATH, '//*[@id="frm"]/div/ul')
lis = tbody.find_elements(By.TAG_NAME, 'li')
# print(lis)

datas=[]

for li in lis:
  title = li.find_element(By.CLASS_NAME, 'atist_info').find_element(By.TAG_NAME, 'a').text
  # singer = li.find_element(By.CLASS_NAME, 'atistname').find_element(By.TAG_NAME, 'b').text
  singer = li.find_element(By.XPATH, '//*[@id="frm"]/div/ul/li[1]/div/div/dl/dd[1]/div/a').text
  release = li.find_element(By.CLASS_NAME, 'cnt_view').text
  song = li.find_element(By.CLASS_NAME, 'songname12').text
  datas.append([title, release, singer, song])
print(datas)

#data\\melon/csv

import pandas as pd
df = pd.DataFrame(datas, columns=('앨범', '가수', '출시일', '노래'))
df.to_csv('day06\\melonhw.csv', encoding='utf-8-sig', index=False) #index는 없고, 있고 없고 차이가 잇나?