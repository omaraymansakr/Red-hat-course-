#this is the same as exercise 8 due to that i wont do it again :)
x = int(input("enter number: "))
y = int(input('enter another number: '))

start = min(x , y)
end = max(x , y)
total = 0
for i in range(start , end+1):
    total+= i
print(total)
