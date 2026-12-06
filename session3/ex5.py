numbers = {0:'zero',1:'one',2:'two',3:'three',4:'four',5:'five',6:"six",7:"seven",8:"eight",9:'nine'}
x = input("enter number: ")
print(x)
for i in range(len(x)):
 print(numbers[int(x[i])],end=' ')