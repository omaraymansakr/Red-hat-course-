def l(text):
    maxlen = 0
    for i in text:
        if len(i) > maxlen:
         maxlen = len(i)
    return maxlen

words = ["try","hi","python","great"]
wid = l(words)
for word in words:
    print(word.rjust(wid))




