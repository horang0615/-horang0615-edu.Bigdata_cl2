import matplotlib.pyplot as plt

# add_subplot('특정위치')
# add_subplot([총 행의 수], [총 열의 수], [subplot 번호])

figure = plt.figure() #객체 만들었어

axes1 = figure.add_subplot(2,2,1)
axes2 = figure.add_subplot(2,2,2)
axes3 = figure.add_subplot(2,2,3)
axes4 = figure.add_subplot(2,2,4)

axes1.plot([0,2]) # y축 데이터
axes2.plot([1,1])
axes3.plot([2,0])
axes4.plot([1,2])
# plt.show()


######
# subplots() : figure 와 subplots 동시 생성
# subplots(생성할 subplot 행, 열)
figure, axes =plt.subplots(2,2) # 4개를 그리겠다는 의미임 , 0,0  0,1 1,0 1,1 생성 위에는 객체 4개 만들었잖아-
axes [0][0].plot([1,1])
axes [1][1].plot([1,2])
# plt.show()


#####
figure = plt.figure()
axes = figure.add_subplot(224) # 2행 2열의 4번째
x = [0,2,4,6]
y = [0,4,0,2]

x2 = [0,1,2,3,4,5,6]
y2 = [1,2,3,4,5,6,7]

axes.plot(x,y,color='r' ,linestyle='dashed', marker="^")
axes.plot(x2,y2,color='k' ,linestyle='dashed', marker="o")
# plt.show()


###막대그래프###

figure = plt.figure()
axes = figure.add_subplot(111) # 2행 2열의 4번째
x = [1,2,3,4]
y = [1,4,3,2]
x2 = [11,12,13,14]
y2 = [11,14,13,12]
axes.bar(x,y)
axes.bar(x2,y2)
# plt.show()

###pie 차트##

figure = plt.figure()
axes = figure.add_subplot(111)
x = [10, 15, 30, 20]
y = ['1a', '2a', '3c', '4d'] #범례
axes.pie(x, labels=y, autopct='%.1f%%') #소수점 첫번째 자리가지 표기
plt.show()