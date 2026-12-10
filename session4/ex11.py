a = [1, 3, 4, 5]
b = [1, 2, 3, 7]

def fun(a, b):
	c= set(a)
	d = set(b)
	return c&d

print(fun(a,b))

