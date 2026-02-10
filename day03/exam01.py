#pandas
#1. singer2.csv를 읽어서 유튜브 조회수가 300000 넘는거 출력

# 읽어야해
import pandas as pd

df = pd.read_csv('day03\\singer2.csv', encoding='cp949', thousands=',') # ,를 제거함 #utf-8이 안되서 딴걸로 열어
# print(df) 잘 읽히는거 확인
print(df['유튜브 조회수'])
print(df[df['유튜브 조회수']>300000]) #콤마 뺀거



#2. 1~ 10까지 합 출력
sum = 0
for i in range (1, 11):
   sum += i
print('sum: ', sum) 


#3. 구구단 출력(2단~9단)

for i in range (2, 10): # range 니까 2~ 9까지
    print(i, '단') # 단으로 출력
    for j in range (1, 10): # 1 ~ 9 까지
        print(i, '*', j, '=', i*j ) # print는 , 의 순서대로 출력이 됨 2 * 3 = 6
    print() # 공백을 줄수있어

#4. 연도만 출력

# 정규식 이용 findall

import re # 정규표현식 모듈 Regular Expression 줄여서 regex : 문자열에서 특정한 패턴을 찾거나, 바꾸거나, 검증

# re에는
#re.search(pattern, string)
#re.findall(pattern, string)
#re.match(pattern, string)
#re.sub(pattern, repl, string)

exam = " 저는 92년에 태어났습니다. 88년에는 올림픽이 있었습니다. 지금은 2025년입니다."
ret1 = re.findall(r'\d+년', exam) # exam에서 ''안의 패턴을 찾아줘 바로 \d 뒤에 숫자에 멈춰
ret2 = re.findall(r'\d.+년', exam) # 첫번째 숫자를 만나고 모두~ greedy 탐욕하고 마지막 년에 멈춰
#92년에 태어났습니다. 88년에는 올림픽이 있었습니다. 지금은 2025년
exam2 = " 저는 92에 태어났습니다. 88년에는 올림픽이 있었습니다. 지금은 2025년입니다."
ret3 = re.findall(r'\d.+?년', exam2) # 첫번째 숫자를 만나고 뒤에 lazy최소하고 뒤따르는 년에 멈춰
print(ret1)
print(ret2)
print(ret3)

# 5. .으로 구분하여 문장 출력
d = ' I have a dog. I am not a girl. You are not alone. I am happy '

ret5 = re.split('\.', d) #.으로 구분해줘
print(ret5)
ret5 = d.split('.')
print(ret5)

#6. mylist에서 짝수만 출력


even_list = []
mylist = [3, 5, 4, 9, 2, 8, 2, 1]
for i in mylist:
  if i %2 == 0:
    even_list.append(i)
    print(even_list) # end ' ' 하니가 옆으로 띄엄띄엄 붙어

    #리스트 함축
even_list2 = [ i for i in mylist if (i%2)==0]
print(even_list2)


#7 animals 리스트에서 새가 저장되어 있는 위치(인덱스)를 저장하는 리스트 출력
animals_pos = []
animals = ['새', '코끼리', '강아지', '새', '강아지', '새']
for i in animals:
   if i == '새' : # 새를 잡아, 인덱스 값을 못잡아
    animals_pos.append(i)
print(animals_pos)


#인덱스 나와
animals_pos1 = []
animals1 = ['새', '코끼리', '강아지', '새', '강아지', '새']
for i in range(len(animals)): # len(animals) = 6
   if animals1[i] == '새' : # 새를 잡아, 인덱스 값을 못잡아
    animals_pos1.append(i)
print(animals_pos1)

# 위치값과 항목을 같이
animals_pos2 = []
animals2 = ['새', '코끼리', '강아지', '새', '강아지', '새']
for i, animal in enumerate(animals2) : 
   if animal == '새':
      animals_pos2.append(i)
print(animals_pos2)

# 8. 문자열에서 무작위로 5개 문자 추출하여 새로운 변수 pw에 하나씩 병합
import random
pw = str()
chars = '한글우수'
for i in range(5):
   pw = pw + random.choice(chars)
print(pw)


import random
pw = str()
chars = '한글우수'
for _ in range(5): # 언더바로 표기해도 괜찮아
   pw = pw + random.choice(chars)
print(pw)

# survey.csv 위에서 5개 출력

df = pd.read_csv('day03\\survey.csv', encoding='cp949')
print(df.head()) # 잘 나오나 확인

# stress 평균
print(df.stress.mean())

#income 합계
print(df.income.sum())

#income 중앙값
print(df.income.median())

#describe() 뭔데
print(df.describe()) #통계치를 알려주는 함수
print(df.income.describe())

print(df.sex.value_counts()) #성별 갯수





