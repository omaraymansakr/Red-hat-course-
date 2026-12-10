def val(num,dict):
    for i in dict:
        dict[i] += num

scores = {"math":80,"english":90,"py":95}
print("before:",scores)
val(5,scores)
print("after:",scores)