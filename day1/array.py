import numpy as np
a = np.array(list(map(int, input().split())))
print("Mean:", np.mean(a))
print("Median:", np.median(a))
print("Variance:", np.var(a))
print("Standard Deviation:", np.std(a))
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))