import pandas as pd

red_df = pd.read_csv('day08/winequality-red.csv', sep=';', header=0, engine='python')
white_df = pd.read_csv('day08/winequality-white.csv', sep=';', header=0, engine='python')

#1. ;를 ,로 구분하여 저장
red_df.to_csv('day08/winequality-red2.csv', index=False)
white_df.to_csv('day08/winequality-white2.csv', index=False)

print(red_df.head())

# 2. 파일 병합
red_df.insert(0, column='type', value='red')
print(red_df.head())
print(red_df.shape) # (1599,13)
print(white_df.head())
white_df.insert(0, column='type', value='white')
print(white_df.head())
print(white_df.shape) #(4898, 13)

wine = pd.concat([red_df, white_df])
print(wine.shape) #(6497,13)
wine.to_csv('day08/wine.csv', index=False)

### 데이터 탐색

# 3. 기본정보 확인

print('------3.기본정보 확인 -------')
print('------info-------')
print(wine.info()) #파일 구성 확인 , dtype float, int 등 정보가 나열 / Column에 fixed acidity 이렇게 공백이 있어서 구분자가 될수있어.

wine.columns = wine.columns.str.replace(' ', '_') #공백을 _ 로 바꾼다!
print(wine.head()) #5개 정도 출력
print(wine.describe()) # describe: 전반적인 통계치를 알려주는 함수
print(sorted(wine.quality.unique())) # 퀄리티에서 중복없는 고유값으로 오름차순 배열 3 4 5 6 
print(wine.quality.value_counts()) #카운팅해


# data 모델링
# describe() 함수로 그룹
print(wine.groupby('type')['quality'].describe()) #type은 2개 red, white 2개 그룹으로 나눠서 서술
print(wine.groupby('type')['quality'].mean()) #평균을 구해
print(wine.groupby('type')['quality'].std()) #표준편차를 구해
print(wine.groupby('type')['quality'].agg(['mean','std'])) #평균과 표준편차

# 4. 그룹 비교 : t-검정 scipy, 회귀분석statsmodels ==> pip install statsmodels 을 인스톨 해서 사용
# 레드 vs 화이트의 quality 평균 차이를 t-검정
from scipy import stats # t-검정
from statsmodels.formula.api import ols, glm #회귀분석

red_wine_quality = wine.loc[wine['type']=='red', 'quality'] #loc는 특정행과 컬럼을 뽑을 수 있어 red에서 뽑고있어
white_wine_quality = wine.loc[wine['type']=='white', 'quality']
stats_value=stats.ttest_ind(red_wine_quality, white_wine_quality, equal_var= False) 
# p-value가 0.05보다 작으면 두 그룹은 유효적인 차이가 있는 것으로 판단.
print(stats_value)# 0.000000~48 이니까. 0.05보다 작아. pvalue=np.float64(4.888069044201508e-22)

#새 텍스트에서 가져옴
Rformula = 'quality ~ fixed_acidity + volatile_acidity + citric_acid + residual_sugar + chlorides + free_sulfur_dioxide + total_sulfur_dioxide + density + pH + sulphates + alcohol'
# 퀄리티는 종속변수, ~ 뒤의 독립변수들이 어떻게 변하는지 보겠다.
regression_result = ols(Rformula, data=wine).fit() #ols는 첫번재가 종속변수, data는 wine/ fit은 훈련 
print(regression_result.summary())

# 훈련을 시켰으니 새 와인 데이터를 가지고 예측해보자.
# 5. 회귀분석모델로 새로운 샘플링 품질 등급 예측하기

sample1 = wine[wine.columns.difference(['quality','type'])] # 기존 데이터에서 2개를 제외한 것을 임으로 sample1이라는 것을 만들었어
sample1 = sample1[0:5][:]
print(sample1)
sample1_predict = regression_result.predict(sample1) #fit한 것을 predict로 예측함
print(sample1_predict) #예측 
print(wine[0:5]['quality']) #정답

#예측의 60%되면 되도 적합. 80~90% 되면 과적합임?????? 과적합은 잘못된 것. 왜????

#새 텍스트 2번째 수식 - 키에 값을 임의로 만들었어
# 두번째 예측에 사용할 샘 플 데이터 만들기(임의의 값을 딕셔너리에 저장) 
data = {"fixed_acidity" : [8.5, 8.1], "volatile_acidity":[0.8, 0.5],
"citric_acid":[0.3, 0.4], "residual_sugar":[6.1, 5.8], "chlorides":[0.055,
0.04], "free_sulfur_dioxide":[30.0, 31.0], "total_sulfur_dioxide":[98.0,
99], "density":[0.996, 0.91], "pH":[3.25, 3.01], "sulphates":[0.4, 0.35],
"alcohol":[9.0, 0.88]}

sample2 = pd.DataFrame(data, columns=sample1.columns) #sample1의 컬럼을 그대로 사용
print(sample2) #data 2개로 이뤄진 sample 2

#예측
sample2_predict = regression_result.predict(sample2)
print(sample2_predict) 

# data가 있으면 병합시키고, 종속변수를 제거해서 훈련시키고, 예측하서 모델링 확인하고, 원하는 sample 가지고 와서 예측 
# 데이터를 다운 받으면 분리를 시켜(함수 이용해서) 훈련용 7: 평가용 3으로 -> 모델링을 찾고 -> 원하는 데이터로 분석

#### 시각화
# 1. 와인 유형에 따른 품질 등급 히스토그램 그리기 ==> pip install seaborn
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style('dark')
# kde(커널밀도추정 : 연속적 확률분포 함수 - 정규분포를 따르지 않더라도 부드러운 확률밀도 함수)
sns.histplot(red_wine_quality, stat='density', kde=True, label = 'red wine' ) #레드와인을 밀도에 따라 히스토그램 그릴거야
sns.histplot(white_wine_quality, stat='density', kde=True, label = 'white wine' )
plt.title('Qulity of Wine Type')
plt.legend()
plt.show()

# 2. 부분 회귀 플롯으로 시각화
import statsmodels.api as sm
others = list(set(wine.columns).difference(set(["quality", "fixed_acidity"]))) #퀄이란 산도 제외한 리스트

#고정산도 그림을 그려보자!
p, resids = sm.graphics.plot_partregress("quality","fixed_acidity", others , data=wine, ret_coords=True) #각각의 속성에 따른 그래프를 그려
plt.show()

# 각각의 속성 나와!
fig = plt.figure(figsize=(8,13))
sm.graphics.plot_partregress_grid(regression_result, fig=fig)
plt.show()

#상관관계가 1에 가까울수록 관계가 있고, 0에 가까울수록 관계가 없다.