import numpy as np
a = np.array(list(map(int, input().split())))
print("Normalization:", (a-np.mean(a))/np.std(a))