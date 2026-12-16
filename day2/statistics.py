class stats:
    def mean(self,data):
        return (sum(data)/len(data))
    def median(self,data):
        data.sort()
        n = len(data)
        if n%2==0:
            med1 = data[n//2]
            med2 = data[(n//2)-1]
            return (med1 + med2) / 2
        else:
            return data[n//2]
    def maximum(self,data):
        max = 0
        for i in range(len(data)):
            if data[i] > max:
                max = data[i]
        return max
    def min(self,data):
        min_val = data[0]
        for i in range(len(data)):
            if data[i] < min_val:
                min_val = data[i]
        return min_val
    def variance(self,data):
        mean = self.mean(data)
        for x in data:
            var = sum((x-mean)**2)
        return var/len(data)

x = stats()
print(x.mean([1, 2, 3, 4, 5, 5]))
print(x.median([1, 2, 3, 4, 5, 5]))
print(x.maximum([1, 2, 3, 4, 5, 5]))
print(x.min([1, 2, 3, 4, 5, 5]))
print(x.variance([1, 2, 3, 4, 5, 5]))
