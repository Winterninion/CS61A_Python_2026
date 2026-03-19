from operator import floordiv,mod
def exactdiv(a,b=20):
    return floordiv(a,b),mod(a,b)
x,y=exactdiv(100,59)
print(x)
print(y)
