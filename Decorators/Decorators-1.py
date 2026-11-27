def god(x):
    def go():
        print("Hello")
        x()
        print("Ok,BYE")
    return go()

@god
def buddha():
    print("My name is buddha")
    
print("======================================================================================")

def god(x):
    def go(*args, **kwargs):
        print("Hello")
        x(*args, **kwargs) 
        print("Ok,BYE")
    return go 

def add(a, b):
    print(a + b)

print("--- Method 1 ---")
result_function = god(add)
result_function(1, 2)      

print("\n--- Method 2 ---")
@god
def new_add(a, b):
    print(a + b)

new_add(5, 5)