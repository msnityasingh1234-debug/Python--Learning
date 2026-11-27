#it will use to do the task occur by short form. 

def cube(x):
    return x*x*x
l = [1,2,3,4,5,6,7,8,9,0,]
me = list(map(cube,l))
print(me)

print("======================================================================================")

a = list(map(lambda x : x*x*x*x,l))
print(a)

print("======================================================================================")