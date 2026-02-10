#https://m.entertain.naver.com/movie

#day06//naver_movie.csv ==>'순위', '제목', '별점', '누적관객수'

#chart(별점) -> 막대/파이그래프

#전체 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol
#전체2 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd
#순위 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_rank__-0JsA > span
#제목 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_title__p5PQs
#별점 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_info__F-d1- > span.Home_star__yoOLH > span
#관객 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_info__F-d1- > span.Home_count__R\+hm8

import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time

driver = wd.Chrome()
driver.implicitly_wait(3) #web드라이버에서 기다리는 코드 - 로딩시간
driver.get('https://m.entertain.naver.com/movie') # 이 주소를 접근할거야
time.sleep(3)

# button=driver.find_element(By.CLASS_NAME,'Home_button_tab__ku0ce')
# button.click => 하단축약
driver.find_element(By.CLASS_NAME,'Home_button_tab__ku0ce').click() # 박스오피스 클릭
time.sleep(3) #driver.implicitly_wait(3)  똑같아 기다려!
driver.find_element(By.CLASS_NAME,'Home_button_group_more__-kCiW').click() # 더보기 클릭
time.sleep(5)

ol = driver.find_element(By.CLASS_NAME, 'Home_section_ranking_list__nlebp')
lis = ol.find_elements(By.TAG_NAME, 'li')
print(lis)

datas=[]

x = []
y = []

for div in lis:
  rank = div.find_element(By.CLASS_NAME, 'Home_rank__-0JsA').find_element(By.TAG_NAME, 'span').text
  # rank = div.find_element(By.CSS_SELECTOR, 'div.Home_rank__-0JsA > span').text
  # print(rank)
  title = div.find_element(By.CLASS_NAME, 'Home_title__p5PQs').text
  x.append(title)
  # print(title)  
  score = div.find_element(By.CLASS_NAME, 'Home_star__yoOLH').find_element(By.TAG_NAME, 'span').text
  y.append(float(score))
  # print(score)
  total = div.find_element(By.CLASS_NAME, 'Home_count__R\+hm8').text
  print(total)
  datas.append([rank, title, score, total])
print(datas)

import pandas as pd
df = pd.DataFrame(datas, columns=('순위', '제목', '별점', '총 관객'))
df.to_csv('day06\\boxof.csv', encoding='utf-8-sig', index=False)

#그래프

import matplotlib.pyplot as plt
import matplotlib as mpl

#한글처리
font_name = mpl.font_manager.FontProperties(fname='c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font',family=font_name)

#막대그래프
plt.bar(x,y)
plt.title('영화평점')
plt.xlabel('제목')
plt.ylabel('점수')
plt.show()

# 파이그래프
plt.pie(y, labels=x, autopct='%.1f%%') #소수점 첫째자리까지!
plt.show()



