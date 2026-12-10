def c(a,b):
   def inner ():
      return a+ b
   return inner
  
print(c(1,2)())    