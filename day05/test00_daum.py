# # url : entertain.daum.net/ranking/keyword

# url = 'https://entertain.daum.net/ranking/keyword'
# import requests
# from bs4 import BeautifulSoup

# headers = {'User-agent' : 'Mozilla/5.0'} 
# req = requests.get(url)
# #다 되면 해더 안넣어도 됨
# soup = BeautifulSoup(req.content, 'html.parser')
# #print(soup) 잘됨

# # 랭킹 : class txt_g
# #mArticle > div.topkey_list > ol > li:nth-child(1) > div.box_keyword > strong > a > span.txt_g

# rankings = soup.select('ol.list_topkey > li')
# print(rankings)
#   for ranking in rankings:
#   rank = 



