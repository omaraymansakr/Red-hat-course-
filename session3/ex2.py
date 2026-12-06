a=[]
while True:
   x= input('enter number:' ) 
   if x == 'end':
      break
   a.append(int(x))
print(a)
print(sum(a))