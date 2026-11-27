import time

t = time.localtime()
date = time.strftime("%Y-%m-%d")
timee = time.strftime("%H:%M:%S", t)

print(date)
print(timee)