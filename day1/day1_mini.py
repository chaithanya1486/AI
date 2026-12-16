#Student Performance Analyzer
#Build a Python program that accepts subject marks, analyzes them using NumPy, and prints a report.

#Your program should:
#1. Store marks in a NumPy array.
#2. Calculate average marks.
#3. Calculate standard deviation.
#4. Find the highest and lowest marks.
#5. Normalize the marks.
#6. Categorize performance based on the average.


import numpy as np
a = np.array(list(map(int, input("Enter subject marks separated by spaces: ").split())))
print("Average of marks", np.mean(a))
print("Standard deviation of marks", np.std(a))
print("Highest mark", np.max(a))
print("Lowest mark", np.min(a))
print("Normalized marks", (a - np.mean(a)) / np.std(a))