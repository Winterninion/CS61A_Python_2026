def mailstone(x):
    length = 1 
    while x > 1:
        print(x)
        if x % 2 == 0 :
            x = x // 2
        else :
            x = x * 3 + 1
        length = length + 1
    return length

print("the return value is :",mailstone(10) )
