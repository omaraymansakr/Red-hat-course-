

def calc(operation):
 a = 5
 b = 10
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