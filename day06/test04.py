import pymysql

#전역변수로 선언
inStr = '''죽는 날까지 하늘을 우러러 한 점 부끄럼이 없기를,
잎새에 이는 바람에도 나는 괴로워했다.
별을 노래하는 마음으로 모든 죽어가는 것을 사랑해야지.
그리고 나한테 주어진 길을 걸어가야겠다.
오늘 밤에도 별이 바람에 스치운다. '''

con = pymysql.connect(host='127.0.0.1', user='JYR',
                      password='1234', database='pythondb', charset='utf8')
cur = con.cursor() #db 연결했어. cursor는 명령어를 실행할 수 잇는 커서 객체 생성
cur.execute('drop table if exists countTable')
cur.execute('create table countTable(onechar varchar(10), count int)') #문자, 개수 / table을 만들었어.

#한글만 카운팅
for ch in inStr :
  if 'ㄱ'<= ch<='힣' :
    cur.execute("select * from countTable where onechar ='"+ch+"'")
    #'"+ch+"' 문자열을 끊어주는 것
    row = cur.fetchone()
    if row == None : #현재 테이블에 문자가 존재하지 않는 경우 --> insert
      cur.execute("insert into counttable values('"+ch+"',"+ str(1)+")")

    else : #현재 테이블에 문자가 존재하는 경우 --> update
      cnt = row[1]
      cur.execute("update counttable set count = "+str(cnt+1)+" where onechar='"+ch+"'")
con.commit()

cur.execute('select * from counttable order by count desc')
print('원문\n', inStr)
print('=================')
print('문자\t 빈도수')
print('=================')

#몇개 있을지 모르니 무한 루프, 
while(True):
  row = cur.fetchone()
  if row == None:
    break
  ch = row[0]
  cnt = row[1]
  print("%4s %5d" %(ch, cnt)) # 포맷을 지정함


# count 개수를 막대 그래프로 표시
count_sql = "select count, count(*) from counttable group by count"
cur.execute(count_sql)
result = cur.fetchall() #데이터를 뭉뜽그려서 가지고 와

x = []
y = []

for row in result:
  x.append(row[0])
  y.append(row[1])

con.close()


import matplotlib.pyplot as plt
import matplotlib as mpl

#한글처리
font_name = mpl.font_manager.FontProperties(fname='c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font',family=font_name)

#막대그래프
plt.bar(x,y)
plt.title('음절 빈도수')
plt.xlabel('음절')
plt.ylabel('개수')
plt.show()

# 파이그래프
plt.pie(y, labels=x, autopct='%.1f%%') #소수점 첫째자리까지!
plt.show()



# cursor 
# 객체 생성: cur = con.cursor() 
# cur로 할 수 있는 일 cur.execute("SQL문") → SQL 실행
# cur.fetchall() → 결과 전부 가져오기
# cur.fetchone() → 결과 한 줄 가져오기
# cur.executemany() → 여러 SQL문 한 번에 실행
# 역할	설명
# SQL 실행자	DB에 쿼리(SELECT, INSERT, UPDATE, DELETE, CREATE TABLE 등)를 보냄
# 결과 수신자	DB로부터 결과(행, 열 등)를 받아옴
# 반복자(Iterator)	for row in cur: 형태로 결과를 반복할 수도 있음
