def onlypositive(numbers):
    num = []
    for i in numbers:
        if i >= 0:
           num.append(i)
    return num

numbers =[2,3,-2,-3,5]
print(onlypositive(numbers))        