def sum(*numbers):
    sumn=0
    for i in numbers:
        sumn += i
    return sumn

numbers =[1,2,3,5]
print(sum(*numbers))