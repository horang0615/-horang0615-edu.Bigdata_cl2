# 작업계획
# url : https://m.entertain.naver.com/movie
# 큰범주 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i
# 작은범주 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd
# 박스오피스 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_section_ranking_tab__tBR\+X > div > button:nth-child(1)
# 더보기 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_more_area__abNmx > button
# 순위 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_rank__-0JsA > span
# 제목 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_title__p5PQs
# 별점 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_info__F-d1- > span.Home_star__yoOLH > span
# 누적 관객수 #feed-v2-renderer-root > div > div > div.Home_comp_home_group__FGHiN.Home_comp_section_ranking__R-Pqh > div > div.Home_group_content__dH9\+i > ol > li.Home_section_ranking_item__iZ4A\+.Home_type_unfold__\+-0Nd > div > div.Home_section_ranking_cover__HVOS9 > a > div.Home_info__F-d1- > span.Home_count__R\+hm8

import pandas as pd
from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time
import re
import numpy as np

driver = wd.Chrome()
time.sleep(1)
driver.get('https://m.entertain.naver.com/movie')
time.sleep(3)

driver.find_element(By.CLASS_NAME, 'Home_button_tab__ku0ce').click()
time.sleep(3)
driver.find_element(By.CLASS_NAME, 'Home_button_group_more__-kCiW').click()
time.sleep(7)

# ol = driver.find_element(By.CLASS_NAME,'Home_section_ranking_list__nlebp')
# print(ol)

ol = driver.find_element(By.CLASS_NAME, 'Home_section_ranking_list__nlebp')
lis = ol.find_elements(By.TAG_NAME, 'li')
print(lis)

datas = []
x = []
y = []

for div in lis:
  rank = div.find_element(By.CSS_SELECTOR,'a > div.Home_rank__-0JsA > span').text
  rank_C = int(re.sub('[^0-9]','', rank))
  # print(rank)
  title = div.find_element(By.CSS_SELECTOR, 'a > div.Home_title__p5PQs').text
  x.append(title)
  # print(title)
  score = div.find_element(By.CSS_SELECTOR, 'span.Home_star__yoOLH > span').text.strip()
  score_val = float(score) if score.replace('.', '', 1).isdigit() else np.nan
  y.append(score_val)
  # print(score)
  
   # 10위 신규개봉이라 별점이 없어 null(NA처리)
  # if score.replace('.', '',1).isdigit():
  #   score_val = float(score)
  # else:
  #   score_val = np.nan
  # 
  # print(score_val)

  audience_num = None
  audience = div.find_element(By.CSS_SELECTOR ,'span.Home_count__R\+hm8').text  
 
  # 10위 신규개봉이라 누적관객수가 없어 결측처리

  if '누적 관객' in audience:
    audience_C = audience.replace(' ', '')
    audience_C = re.sub('[^0-9만]', '', audience_C)
    # print(audience_C)
    if '만' in audience_C:
      num = float(re.sub('[^0-9]','',audience_C)) * 10000
    else:
      num = float(re.sub('[^0-9]','',audience_C))
    audience_num = num 
    # print(audience_num)

  datas.append([rank_C, title, score_val, audience_num])
print(datas)

# csv

df = pd.DataFrame(datas, columns=['rank', 'title', 'score', 'audience'])
df.to_csv('test\\naver_movie.csv', encoding='utf-8-sig', index=False)

df_score = df.dropna(subset=['score']).copy()
df_pie = df.dropna(subset=['score']) 
df_pie = df_pie[df_pie['score'] > 0] 
# print(df_score)

x1 = df_pie['title'].tolist()
y1 = df_pie['score'].tolist()

# 그래프
import matplotlib.pyplot as plt
import matplotlib as mpl

font_name = mpl.font_manager.FontProperties(fname='c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font',family=font_name)

# 영화 별 별점

plt.figure(figsize=(10,6))
plt.bar(x,y)
plt.xticks(rotation=30, ha='right', fontsize=10)
plt.title('영화평점')
plt.ylabel('별점')
plt.xlabel('영화 제목')
plt.subplots_adjust(bottom=0.25)
plt.ylim(0, 10)
plt.show()

plt.figure(figsize=(12,12))
plt.pie(y1, labels=x1, autopct='%.1f%%', startangle=140)
plt.title('영화 평점 비율')
plt.show()




