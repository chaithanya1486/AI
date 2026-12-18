import numpy as np
from statistics import mode

n = int(input("Enter the number of elements:"))
x = []
for i in range(n):
    row = list(map(int, input(f"Enter the elements of row {i+1}: ").split()))
    x.append(row)

x = np.array(x)
study = x[:,0]
marks = x[:,1]
extra = x[:,2]

print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Mode:", mode(marks))
print("Standard deviation:",np.std(marks))
print("Variance:",np.var(marks))

q1 = np.percentile(marks,25)
q2 = np.percentile(marks,50)
q3 = np.percentile(marks,75)

print("Q1:",q1)
print("Q2:", q2)
print("Q3:",q3)

print("IQR =", q3 - q1)

lower = q1 - 1.5*(q3-q1) 
upper = q3 + 1.5*(q3-q1) 

outliers = marks[(marks<lower)|(marks>upper)]
print("Outliers=",outliers)

passed = marks>=40

p = np.sum(passed)/len(marks)
print("Probability of passing:",p)

print("Covariance:",np.cov(study, marks))
print("Correlation:",np.corrcoef(study,marks))

print("HELLO WORLD")
