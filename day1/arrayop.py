import numpy as np
a = np.array(list(map(int, input().split())))
b = np.array(list(map(int, input().split())))
c = a + b
print("sum of two arrays:",c)
print("Multiplication of two arrays:", a*b)
print("Subtraction of two arrays:", a-b)
print("Division of two arrays:",a/b)