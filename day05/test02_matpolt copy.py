import matplotlib.pyplot as plt
import numpy as np

points = np.array([ [1,1], [1,2], [1,3], 
                   [2,1], [2,2], [2,3], 
                 [3,1], [3,2], [3,3], 
                  ])
print(points)
print(points.shape)
#plt.plot(points[:,0], points[:,1]) # [행 모든 것, 컬럼 0자리, 1자리]
#plt.plot(points[:,0], points[:,1], "ro") #속성 줄수있어 ro 하니까 빨간 동그라미 새겨, r레드 o 동구라미, bs b 블루 s 스퀘어 사각
# plt.show()

n = np.array([2.5, 2])
plt.plot(n[0], n[1], 'ro') #님피, 시본- 다양한 그래프 라이브러리 있어 x축, y축
plt.show()


