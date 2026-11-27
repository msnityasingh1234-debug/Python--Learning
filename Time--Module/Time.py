import time

def using_while():
    i = 0
    while i <= 50:
        print(i)
        i += 1

def using_for():
    for j in range(50):
        print(j)
        
init = time.time()
using_while()
t1  = time.time() - init

init = time.time()
using_for()
t2 = time.time() - init

print("-----------------")
print(t1)
print(t2)