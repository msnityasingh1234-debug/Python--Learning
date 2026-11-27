NAME = ["manav","salunke","faheem"]
for name in NAME:
    print(name)

print("======================================================================================")

NAME = ["manav","salunke","faheem","laksh","rohit"]
for el in NAME:
    print(f"{el.title()} are human")

print("======================================================================================")

NAME = ["manav","salunke","faheem","laksh"]
for p in NAME:
    print(f"{p.title()} is a human")
    print(f"{p.title()} is a boy \n")

print("======================================================================================")

for value in range(1,5):#not conatin the last one
    print(value)

print("======================================================================================")

number= list(range(1,10))
print(number)
number = list(range(1,10,2))
print(number)
number = list(range(2,10,2))
print(number)

print("======================================================================================")

squares = []
for el in range(1,9):
    square = el** 2
    squares.append(square)
print(squares)

print("======================================================================================")

box = [value**2 for value in range(1,11)]
print(box)

print("======================================================================================")

el = ["manav","salunke","faheem","laksh","rohit","ishant","pranay"]
print(el[0:3])
print(el[:2])
print(el[2:])
print(el[-2:])
print(el[:-4])

print("======================================================================================")

god = ["buddha","zeus","posiden","thor","odin","hercuris"]
print("The Greatest gods of all time :-")
for el in god[0:4]:
    print(el)
print("======================================================================================")
food = ["pizza","oreo","burger"]
food_1 = food[:]#[:]means slicing starts from 0 and end to last one
print(food_1)

print("======================================================================================")

food = ["pizza","oreo","burger"]
food_1 = food[:]#[:]means slicing starts from 0 and end to last one
print("\nMY FOOD:")
print(food)
print("\nFRIENFS FOOD:")
print(food_1)

print("======================================================================================")

#TUPPLES:-
DIM = (200,20,2)
print(DIM[0])
print(DIM[1])
print(DIM[2])

print("======================================================================================")

dim = (1000,100,10,1)
for el in dim:
    print(el)

print("======================================================================================")

di = (3000,300,30,3)
print("WRITE NUMBERS:")
for el in di:
    print(el)

print("======================================================================================")

ko=[3,1,2]
ko.append(4)#add a element in the end
print(ko)
ko.sort()
print(ko)
ko.sort(reverse=True)
print(ko)
ko.reverse()
print(ko)
ko.insert(1,5)
print(ko)
ko.remove(1)
print(ko)
ko.pop(3)#destroy the writtern after it
print(ko)

print("======================================================================================")

tup=(1,6,)
print(type(tup))
tup1=(1,9,0,9,8)#right way to write single value tuple
print(tup1)
tup2=(3,9,0,8,7,1,10,11,3,3,3,3,3,3,)
print(tup2[0])
print(tup2.index(10))
print(tup2.count(3))

print("======================================================================================")