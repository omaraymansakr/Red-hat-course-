def sum(*numbers):
    sumn=0
    for i in numbers:
        sumn += i
        avg = sumn / i
    return sumn , avg


numbers =[1,2,3,5]
print(sum(*numbers),)