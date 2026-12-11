def calculate(a,b):
    sum=a+b
    return sum

print(calculate(10,20))


def expences(breakfast:int , lunch:int)->int:
    total_expence=breakfast+lunch
    return total_expence
print(expences(50,100))

def total(*args):
    totalsum=sum(args)
    return totalsum
print(total(10,20,30))

def details(**kwargs):
    print(kwargs["Age"])
    
details(name="Prajwal",Age=25)