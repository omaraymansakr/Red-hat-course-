days = ['sun','mon','tues','wednes','thurs','fri','satur']
x=0
for i in days:
   print(days[x]+'day')
   x+=1
#Another way..______________
days = ['sun','mon','tue','wed','thu','fri','sat']
d = ['day','day','sday','nesday','rsday','day','urday']
for i in range(len(days)):
  print(days[i] + d[i])
