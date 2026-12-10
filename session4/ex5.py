operation = int(input('enter 1.add,2.sub,3.multi,4.divide,5.quit: '))
a = int(input('enter number: '))
b = int(input('enter number: '))

def calc(operation):
 if operation ==  1:
  return a + b
 elif operation == 2:
  return a -b
 elif operation == 3:
  return a *b
 elif operation == 4:
  if b != 0:
   return a/b
  else:
   return "math error"
  
print(calc(operation))