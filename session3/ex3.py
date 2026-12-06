d = 0
a = set()
while True:
   x= input('enter number:' ) 
   if x == 'end':
      break
   num = int(x)
   if num in a:
      d+=1
   else: 
    a.add(int(x))
print(a)
print('duplicates:',d)