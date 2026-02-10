from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import urllib.request as req

url = "https://www.google.com/imghp"

# 검색창에 name q에 입력을 해서 엔터져야지 검색이 됨. 

query = "호시"
driver = webdriver.Chrome()
driver.get(url)
time.sleep(3)

search_box = driver.find_element(By.NAME,'q')
search_box.send_keys(query)
search_box.submit() # 호시입력하고 제출됨

time.sleep(5)

#현재 페이지의 세로 스크롤의 위치
last_height = driver.execute_script("return window.scrollY") 
print(last_height)

interval = 2
#현재페이지의 전체스크롤 구하기
pre_height = driver.execute_script("return document.body.scrollHeight")
print(pre_height)
while True:
  driver.execute_script("window.scrollTo(0,document.body.scrollHeight)") #0부터 현재페이지 끝까지 스크롤 내려가
  time.sleep(interval) # 내려가는데 2초정도 기다리도록

  curr_height = driver.execute_script("return document.body.scrollHeight")
  if curr_height == pre_height:
  
#현재 높이가 이전 높이와 같다면
    break
  pre_height = curr_height #무한 스크롤 구조


#경로지정하여 폴더 생성

# f"" --> f-string : 문자열안에 변수를 {} 중괄호 쓸수 있어. 백틱?
save_path = f"C:/Users/it/Desktop/BIGDATA_P/data/google/{query}" 
import os 
if not os.path.exists(save_path):
  os.makedirs(save_path)


img_elements = driver.find_elements(By.CSS_SELECTOR,'div.H8Rx8c img.YQ4gaf') #공통클래스 찾아 YQ4gaf


imgs = []
for index, img in enumerate(img_elements):
  try: 
    img_src = img.get_attribute('src') #이미지 속성을 이용
    img_alt = img.get_attribute('alt')
    if img_src and "http" in img_src: #다운은 http
      imgs.append({'src' : img_src, 'alt' : img_alt})

      #다운로드
      req.urlretrieve(img_src,f"{save_path}/{query}_{index}.png")

      print(f"{index} : 다운로드 완료 = {img_alt}")

   # print(f"{index} : {img_alt}")
    print(f"{index} : {img_src}")  

  except:
    pass

driver.close()


