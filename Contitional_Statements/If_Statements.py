cars = ["bmw","audi","ferrai","lambogini","buggati","pagani"]
for el in cars:
    if el == "pagani":
        print(el.upper())
    else:
        print(el.title())

print("======================================================================================")

requested = "mushrooms"#!= means not equal
if requested != "pizza":
    print("TRY AGAIN")

print("======================================================================================")

banana = ["apple","orange","milk"]
user = "mango"
if user not in banana:
    print(f"{user.title()} come another day")

print("======================================================================================")

age = 14
if age >= 14:
    print("OK")

print("======================================================================================")

age = 15
if age >= 19:
    print("OK ITS A NICE AGE")
else:
    print("sorry")

print("======================================================================================")

bank = "10000000$ trillion"
if bank >= "10000000000000000000000000000000000000000000000000000000000000$ trillion":
    print("MANAV")
elif bank <="10000000$ trillion":
    print("ELON MUSK")
else:
    print("KAAMCHOR")

print("======================================================================================")

life = ["GOD","GOD1"]
if "GOD" in life:
    print("ok-1")
if "DEVIL" in life:
    print("BLOODY")
if "GOD1" in life:
    print("OKOKOKOKOK")

print("======================================================================================")

troping = ["mushroom","cheese","black_paper"]
for el in troping:
    print(f"adding {el}")

print("======================================================================================")

color = ["BLACK","RED","GREY","GREEN"]
for el in color:
    if "BLACK" in el:
        print("ITS A NICE COLOR")
    else:
        print(f"COLOR:{el}")

print("======================================================================================")

requested = []
if requested:
    for requested in requested:
        print("what to add")
    print("finish")
else:
    print("you need plain")

print("======================================================================================")

car_color = ["BLACK","WHITE","RED","MONEY"]
color = ["MONEY","BLACK"]

for color in color:
    if color in car_color:
        print(f"PAINT:{color}")
    else:
        print(f"SORRY BI=UT WE NOT HAVE {color.upper()}")

print("======================================================================================")

a = 300
b = 3000
print("A") if a > b else print("=") if a==b else print("B")

print("======================================================================================")

p = 9009
o = 9000
c = 9 if p > o else print("Not valid")
print(c)