import csv
import re
f = open('day02\\popSeoul.csv','r')
reader = csv.reader(f)
# print(reader)

# 숫자 ,(천단위) 제거하기
# 문자를 숫자(float)로 변환하기

output = []
for i in reader:
  tmp = []
  for j in i:
    if re.search(r'\d',j) :  #숫자라면
       tmp.append(float(re.sub(',','',j)))
    else :
        tmp.append(j)   
  # print(tmp)
  output.append(tmp)
# print(output)  

# '구', '한국인', '외국인', '외국인 비율(%)'    
#  '외국인 비율(%) 이 5%로 넘는것만 리스트에 담아 출력

result =[['구','한국인','외국인','외국인비율(%)']]
for i in output:
   try:
    foreign =  round(i[2]/(i[1]+i[2])*100,1)
    # print(foreign)
    if foreign > 5 :
      result.append([i[0], i[1],i[2],foreign])
   except:
    pass
   
print(result)

# result 를 파일(foreign.csv)로 내보내기
# with open('foreign.csv','w',newline='', encoding='utf-8') as f :
#   a = csv.writer(f)
#   a.writerows(result)

# result  리스트를 문자열로 변환
# row_str = ','.join(map(str,result))
# with open('foreign1.csv','w',encoding='utf-8') as outFile:
#   outFile.write(row_str)

   