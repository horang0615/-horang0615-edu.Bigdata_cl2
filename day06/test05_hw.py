#숙제 : 데이터 집어넣어보자!

from selenium import webdriver as wd
from selenium.webdriver.common.by import By
import time

driver = wd.Chrome()
driver.implicitly_wait(2)
driver.get('https://shop.weverse.io/ko/shop/KRW/artists/7')
time.sleep(3)

# 전체 //*[@id="__next"]/main
# 전체 #__next > main > section > div > div.sc-5bb3c4f6-3.dwsrqc > div:nth-child(1) > article > div.sc-18f91978-0.hSKmWb > ul
#상품명 #__next > main > section > div > div.sc-5bb3c4f6-3.dwsrqc > div:nth-child(1) > article > div.sc-18f91978-0.hSKmWb > ul > li:nth-child(1) > a > figure > figcaption > div:nth-child(1) > p
#가격 #__next > main > section > div > div.sc-5bb3c4f6-3.dwsrqc > div:nth-child(1) > article > div.sc-18f91978-0.hSKmWb > ul > li:nth-child(1) > a > figure > figcaption > div:nth-child(1) > div > div > div > strong

body = driver.find_element(By.CSS_SELECTOR, '#__next > main > section > div > div.sc-5bb3c4f6-3.dwsrqc > div:nth-child(1) > article > div.sc-18f91978-0.hSKmWb > ul')
lis = body.find_elements(By.CLASS_NAME, 'sc-18f91978-2 eIGiEw')
print(body)

# datas=[]

for div in lis:
  title = div.find_element(By.CSS_SELECTOR, 'p.sc-c17e2bcf-9 cyLwds').text
  # price = div.find_element(By.CLASS_NAME, 'sc-7f55e8f5-2 goJKBe').text

# datas.append([title, price])
# print(title)
