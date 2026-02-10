# https://www.melon.com/search/total/index.htm?q=%EC%84%B8%EB%B8%90%ED%8B%B4&section=&mwkLogType=T

# 해당 페이지의 아티스트 명, 멤버명, 활동장르

import requests
from bs4 import BeautifulSoup

header = {'User-agent' : 'Mozilla/5.0'} #크롬쓰는걸 알림
req = requests.get('https://www.melon.com/search/total/index.htm?q=%EC%84%B8%EB%B8%90%ED%8B%B4&section=&mwkLogType=T', headers=header) #헤더 설정함
soup = BeautifulSoup(req.content, 'html.parser')
# print(soup) 잘됨

#전체: #frm_searchArtist > div > table > tbody
#곡명 :#frm_searchArtist > div > table > tbody > tr:nth-child(1) > td:nth-child(3) > div > div > a.fc_gray
#아티스트 : #artistName > a
#앨범 : #frm_searchArtist > div > table > tbody > tr:nth-child(1) > td:nth-child(5)


tbody = soup.select_one('#frm_searchArtist > div > table > tbody')
#print(tbody) 잘나옴
trs = tbody.select('tr')
#print(trs) 잘나옴

svt = []
for seventeen in trs:
  title = seventeen.select_one('td > div > div > a.fc_gray').text
  #print(title) 잘나옴
  artist = seventeen.select_one('#artistName > a').text
  #print(artist) 잘나옴
  album = seventeen.select_one('td:nth-child(5)').text.strip() #공백!!!!!!!!!!!!!!!!!!!!!!!!!!!!
  #print(album) 잘나옴
  svt.append([title, artist, album])
print(svt)

#파일로 내보내기
import pandas as pd
df = pd.DataFrame(SVT, columns =('제목', '가수', '앨범'))
df.to_csv('day04\\melon_SVT.csv', encoding='utf-8-sig', index=False)

#클래스명
#전체: div.atist_dtl_info
#아티스트명 : strong.fcserch
#멤버명 : a.artistname 
#활동장르 : #actGenreName .genre-text