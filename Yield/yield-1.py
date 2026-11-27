#yield keyword is used to create generator functions. 
# Unlike return, which exits the function, yield returns one value at a time and pauses the function. 
# When called again, the function resumes execution from where it was paused.

def num():
    yield 1
    yield 2
    yield 3
for el in num():
    print(el)

print("======================================================================================")

def fun(m):
    for el in range(m):
        yield el

for n in fun(5):
    print(n)

print("======================================================================================")

def my_generator():
    yield "Hello world!!"
    yield "Python"

g = my_generator()
print(type(g))  
print(next(g)) 
print(next(g))