x = 10

def fun():
    global x
    x = 100
    
    global y    
    y = 5
    print(y)
    
fun()
print(x)
print(y)