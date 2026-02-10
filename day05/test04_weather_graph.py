import pandas as pd

df = pd.read_csv('day05\\weather_1002.csv', encoding='utf-8-sig', index_col='지역') #index_col= 속성 지역을 기준으로 데이터가 세팅
# print(df)

# 서울, 인천, 대전, 대구, 광주, 부산 추출
# 데이터프레임에서 특정 행을 추출하는것 loc 특정 행 특정 열, iloc)

# print(df.loc[['서울', '부산']]) # 특정 행 , 특정 열 뽑아

print(df.loc[['서울', '인천', '대전', '대구', '광주', '부산']]) 

city_df = df.loc[['서울', '인천', '대전', '대구', '광주', '부산']]

#그래프

import matplotlib.pyplot as plt
import matplotlib as mpl

#한글 처리 = 폰트매니져 임포트
font_name = mpl.font_manager.FontProperties(fname = 'c:/Windows/fonts/malgun.ttf').get_name()
mpl.rc('font', family=font_name)

#bar 차트 속성을 찾아서 써야해
ax = city_df.plot(kind='bar', title = '날씨', figsize=(9,6), fontsize=12, legend=True) #막대그래프를 그림, 기본값은 트루야
ax.set_xlabel('도시')
ax.set_ylabel(['기온','습도'])
plt.show()

######
figure = plt.figure()
axes = figure.add_subplot(121) # 1행 1열 첫번째 221 2행 2열 1
xdata = ['서울', '인천', '대전', '대구', '광주', '부산']
axes.bar(xdata, city_df['현재기온'])
plt.legend(['기온'])


axes2 = figure.add_subplot(122) 
axes2.bar(xdata, city_df['습도'])
plt.legend(['습도'])
plt.show()

#########

figure = plt.figure() #객체 만들고
axes = figure.add_subplot(111) 
axes.plot(xdata, city_df['현재기온'])
axes.plot(xdata, city_df['습도'])
plt.legend([기온, 습도])
plt.show()