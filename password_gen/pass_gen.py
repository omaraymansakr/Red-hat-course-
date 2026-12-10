import random
import string
def r():
    password = (random.choices(string.ascii_letters, k=5)
                + random.choices(string.digits, k=5)
                + random.choices(string.punctuation, k=5))
    random.shuffle(password)
    return ''.join(password)

print('password:',r())


