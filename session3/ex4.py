d=0
t = set()
while True:
    x = input('enter a text: ')
    if x == 'end':
        break
    text= x
    if text in t:
        d+=1
    else:
     t.add(x)
print(sorted(t))
print(d)