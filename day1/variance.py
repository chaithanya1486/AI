a = list(map(int, input().split()))
mean = sum(a) / len(a)
for i in range(len(a)):
    a[i] = (a[i]-mean)**2
print(sum(a)/len(a))