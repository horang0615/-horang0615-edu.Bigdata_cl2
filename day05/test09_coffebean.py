import pandas as pd
from bs4 import BeautifulSoup
from selenium import webdriver
import time


def CoffeeBean_store(result) :
  CoffeeBean_URL = "https://www.coffeebeankorea.com/store/store.asp"
  wd = webdriver.Chrome()

  for i in range(1, 10) :
    wd.get(CoffeeBean_URL)
    time.sleep(20)
    try:
      
      wd.execute_script('storePop2(%d)' %i)
      time.sleep(20)
      html = wd.page_source #전체 읽어와서
      
      soupCB = BeautifulSoup(html, 'html.parser') #정적으로 분석
    
      #matizCoverLayer0Content > div > div > div.store_txt > h2
      store_name_h2 = soupCB.select('div.store_txt > h2')
      store_name = store_name_h2[0].string #매장명

      #div > div.store_txt > table > tbody > tr > tb
      store_info = soupCB.select('#div > div.store_txt > table > tbody > tr > tb')
      store_address_list = list(store_info[2])
      store_address = store_address_list[0]
      store_phone = store_info[3].string
      result.append([store_name]+[store_address]+[store_phone])
    except : 
      continue
  return


def main() :
  result = []
  print('CoffeeBean Store Crawling >>>>>>>>>>>>>>>>>>>> ')
  CoffeeBean_store(result)
  print(result)
  CB_tbl = pd.DataFrame(result, columns=('store', 'address', 'phone'))
  CB_tbl.to_csv('day05\\CoffeeBean.csv', encoding='utf-8-sig', mode='w', index=True)
  print('CoffeeBean.csv 파일 저장 완료>>>')
main()