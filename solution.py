import numpy as np
import matplotlib.pyplot as plt

x = np.array(input('Выборка: ').split(), float)
q = float(input('Вероятность: '))
print('Квантиль:', np.quantile(x, q, method='inverted_cdf'))
v, n = np.unique(x, return_counts=True)
pad = np.ptp(x) or 1
plt.step(np.r_[v[0]-pad, v, v[-1]+pad], np.r_[0, 0, np.cumsum(n) / len(x)], where='pre')
plt.show()

