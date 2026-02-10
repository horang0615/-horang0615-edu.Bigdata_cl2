import pandas as pd
from html import unescape
import json
import re

# df = pd.read_json('임상연구_naver_blog.json', 'r', encoding='utf-8-sig')
# print(df)

with open('임상연구_naver_blog.json', 'r', encoding='utf-8-sig') as search:
  data = json.load(search)
# print(data)

titles = [item['title'] for item in data]
# print(titles)

clean_titles = []
for t in titles:
  t = re.sub('<.*?>', '', t)
  t = unescape(t)
  t = re.sub(r"[\'\"“”‘’]", "", t)
  clean_titles.append(t.strip())
# print(clean_titles)

df = pd.DataFrame(clean_titles, columns=['title'])
print(df)