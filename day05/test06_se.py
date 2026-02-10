# pip install selenium ==내 크롬버전 맞춰

from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time

driver = wd.Chrome() # 경로는 내 파일들 있는 곳이랑 똑같아
driver.get('https://naver.com/')
time.sleep(5)
driver.find_element(By.ID,'query').send_keys('파이썬')
 #요소 하나일때 찾는 셀레늄함수 , By도 셀레늄이 가지고 있어서 임포트 시킴, 네이버 소스검사에서 찾은 아이디 쿼리 찾아줘
#send_keys('파이썬') 입력해라
driver.find_element(By.CLASS_NAME, 'btn_search').click()
#파이썬 입력하고 검색버튼 누르는거니까 거기 클래스를 찾아서 넣고 클릭 함수를 집어넣음
time.sleep(5) # 파이썬 검색이 실행하니까 자동으로 이뤄짐






# driver = wd.Chrome() # 경로는 내 파일들 있는 곳이랑 똑같아
# driver.get('http://www.google.com/')
# time.sleep(5)
# search_box = driver.find_element_by_name('q')
# search_box.send_keys('ChromeDriver')
# search_box.submit()
# time.sleep(5) # Let the user actually see something!
# driver.quit()

## 위에꺼가 안나왔어

