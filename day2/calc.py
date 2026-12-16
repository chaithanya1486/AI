class calc:
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b

x = calc()
print(x.add(10,20))
print(x.sub(20,10))
print(x.mul(10,20))
print(x.div(20,10))
