#prime
n = int(input("Enter the number"))
sum =0
for i in range(2, n):
    if n % i == 0:
        print("Not a prime number")
        break
else:
    print("Prime number")
    sum = sum+n
print("Sum of those prime numbers = ", sum)

#fibonacci
n = int(input("Enter the number"))
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    a,b = b,a+b