print("HELLO WORLD!")

print("======================================================================================")

message = "HELLO WORLD!"
print(message)

print("======================================================================================")

name = "manav"
print(name.title())

print("======================================================================================")

name = "Manav Singh"
print(name.upper())
print(name.lower())

print("======================================================================================")

name1 = "MANAV"
name2 = "SINGH"
print(f"{name1} {name2}")

print("======================================================================================")

name1 = "mom"
name2 = "........"
full = f"{name1}{name2}"
print(f"ok,{full.title()}")

print("======================================================================================")

name1 = "mom"
name2 = "........"
full = f"{name1}{name2}"
message = f"ok,{full.title()}"
print(message)

print("======================================================================================")

print("\tMANAV")
print("\nMANAV")

print("======================================================================================")

print("LANGUAGE:\n\tJAPENESE\n\tRUSSIAN\n\tITTRIAN")

print("======================================================================================")

K = "manav" 
print(K.rstrip()) 
print(K.lstrip()) 
print(K.strip())  
print(K.rsplit("!"))
print(K.replace("manav","God"))
print(K.capitalize())
print(K.center(50))
print(K.count("a"))
print(K.endswith("av"))
print(K.endswith("a",1,4))
print(K.find("av"))
print(K.index("av"))# use when we want if it is not found then exit the programme
print(K.isalnum()) #isalnum = A-Z,a-z,0-9
print(K.isalpha()) # isalpha = A-Z,a-z,and if it contains 0-9 then return false
print(K.islower())
print(K.isprintable())
print(K.istitle())
print(K.isspace())
print(K.startswith("m"))
print(K.swapcase())

print("======================================================================================")

c,f=2,4
er="ug"
print(2*er*4)

print("======================================================================================")

AGE = 12_22_33_33
print(AGE)

print("======================================================================================")

gff,e3=-12,5
r6=gff//e3 # // Divides the numbers and rounds down to the next lowest whole
print(r6,gff/e3)

print("======================================================================================")

print("hihihihihihhihihih",end=" ")
print("OPOPOPOP[P]")

print("======================================================================================")

print("hihihihihihhihihih",end=" 121212 ")
print("OPOPOPOP[P]")

print("======================================================================================")

letter = "Hi {} how are you?"
name = "Manav"
print(letter.format(name))

print("======================================================================================")

xt = "For only {price:.3f}"
print(xt.format(price = 76688.798798798798))

print("======================================================================================")

print(f"Hi my name is {{manav}}")

print("======================================================================================")

print("hihihihihihhihihih",end=" ")
print("OPOPOPOP[P]")

print("======================================================================================")

print("hihihihihihhihihih",end=" 121212 ")
print("OPOPOPOP[P]")

print("======================================================================================")

a = "MANAV-14-PYTHON"
print(a.split("-"))

print("======================================================================================")

x, y = input("Enter two numbers: ").split()
print(x , y)

print("======================================================================================")

x, y, z = 1, 2.5, "Python"
print(x,y,z)