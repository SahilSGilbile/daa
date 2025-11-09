
def fibo_recursive(n):
    if n<=1:
        return n
    else:
       
       return fibo_recursive(n-1) + fibo_recursive(n-2)
    

def fibo_itretive(n):
    if n<=1:
        return n
    a=0
    b=1
    for i in range(2,n+1):
        a,b=b,a+b
    return b

print(fibo_recursive(6))
print(fibo_itretive(6))

