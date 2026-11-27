# it will filter the list based on conditions of the input to generate the output.

a = [1,2,3,4,5,6,7,8,9,]
b = filter(lambda x : x % 3 == 0,a)
print(list(b))

print("======================================================================================")

a = ["apple" , "banana" , "mango"]
b = filter(lambda w  : len(w)>5,a)
print(list(b))

print("======================================================================================")

a = ["manav",None,"","","Banana"]
b = filter(None,a)
print(list(b))

print("======================================================================================")

def star(w):
    return w.startswith("a")

l = ["manga", "banana", "watermelon"]
o = filter(star, l)
print(list(o))

print("======================================================================================")