def c():
   def inner (a,b):
      return a+ b
   return inner
  
print(c()(5,2)) 