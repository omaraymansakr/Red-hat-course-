def positive(*args,num=0):
    c =0
    for i in args:
        if i > num:
            c +=1
    return c

print(positive(5,3,2,-5,-10,-9))       