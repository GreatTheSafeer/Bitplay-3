a=34
b=24
a=a+b
b=a-b
a=a-b
print(f"swapping a={a} and b={b}")

def traditional_swapping(a,b):
    temp=a
    a=b
    b=temp
    res=f"the value of a and b after swapping a={a} and b={b}"
    return res

print(traditional_swapping(1,2))
print(traditional_swapping(1111127651156753675672765317655,95897589475389573538957345897))

def swappping(a,b):
    a=a^b
    b=a^b
    a=a^b
    res=f"after swpping the a={a} and b={b}"
    return res
a=int(input("enter the number a:"))
b=int(input("enter the number b:"))  
print(swappping(a,b))
