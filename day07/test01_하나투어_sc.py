# 제주도 > 호텔 검색 후 호텔이름, 별점, 가격  -> 파일 내 보내기 hanatour.csv -> 별점에 대한 그래프 -> db테이블 추가
#https://www.hanatour.com/all-search?page=1&tab=hotel&keyword=%EC%A0%9C%EC%A3%BC%EB%8F%84&pageSize=20#

# 전체 #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list
# 호텔이름 #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.tit.eps2 > strong
# 별점 #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.rating > strong
# 리뷰개수 #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.rating > span
# 가격 #contents > div.ly_wrap.list_result_wrap > div.inr.right > div:nth-child(2) > div.prod_list > ul > li:nth-child(1) > div > div.txt_info > div.price > div > div > strong

import pymysql
import pandas as pd
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import matplotlib.pyplot as plt
import matplotlib as mpl
import time
import re

#제주도 > 호텔 검색후
driver = wd.Chrome()
time.sleep(1)
driver.get('https://www.hanatour.com/mma/smn/EX00000020')
time.sleep(1)
driver.find_element(By.ID, "input_keyword").send_keys('제주도')
driver.find_element(By.CLASS_NAME, 'btn_search').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="contents"]/div[2]/ul/li[3]/a').click()
time.sleep(1)

# 호텔이름, 별점, 가격

hana = driver.find_element(By.CLASS_NAME, 'prod_list')
lis = hana.find_elements(By.TAG_NAME, 'li')

datas=[]

x = []
y = []

for div in lis:
  name = div.find_element(By.CLASS_NAME, 'tit.eps2').text
  # print(name) 잘나옴
  score = div.find_element(By.CLASS_NAME, 'rating').find_element(By.TAG_NAME, 'strong').text
  score = (float(score))
  # print(score) 잘나옴
  price = div.find_element(By.CLASS_NAME, 'price').find_element(By.CSS_SELECTOR, 'div > div > strong').text
  price = re.sub('[",]', '', price)
  price = int(price)
  # print(price)
  datas.append([name, score, price])
# print(datas)

# 1. 파일로 내보내기 -> hanahotel.csv
df= pd.DataFrame(datas, columns=('호텔명', '별점', '가격'))
df.to_csv('day07\\hanahotel.csv', encoding='utf-8-sig', index=False)


# 2. 별점에 대한 막대 그래프

x = [i[0] for i in datas]
y = [i[1] for i in datas]

#한글처리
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





