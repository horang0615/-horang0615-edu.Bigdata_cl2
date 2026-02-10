import pymysql
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib as mpl

df = pd.read_csv('day07/hanahotel.csv', encoding='utf-8-sig')
# print(df)

#DB 연결
con = pymysql.connect(host='127.0.0.1', user='JYR',
                      password='1234', database='pythondb', charset='utf8')
cur = con.cursor() 

cur.execute('drop table if exists hanahotel')
cur.execute('create table hanahotel(`name` varchar(255), `score` float, `price` int)')

# insert 쿼리
insert_sql = "insert into hanahotel(`name`, `score`, `price`) values(%s, %s, %s)"

for i, row in df.iterrows():
  cur.execute(insert_sql,(row['호텔명'], row['별점'], row['가격']))
print("저장완료")
con.commit()
# con.close()

# 파이 그래프 그리기

#truncate(score, 0) -> (숫자, 자릿수) -> 숫자를 지정한 자리수까지만 남기고 뒤는 버리는 함수, 소수점 버리고 정수만 남기
# 참고: truncate()는 버림, round()는 반올림, floor()는 내림, ceil()은 올림
# count(truncate(score,0)) 소수점 버린 데이터만 묶어서 카운팅
# group by로 묶어줘 4점, 5점

count_sql = "select truncate(score, 0), count(truncate(score,0)) from hanahotel group by truncate(score,0)"
cur.execute(count_sql)
result = cur.fetchall()

x=[]
y=[]
for row in result:
  x.append(row[0])
  y.append(row[1])

con.commit()
con.close()

plt.pie(y, labels=x, autopct='%.1f%%')
plt.show()

