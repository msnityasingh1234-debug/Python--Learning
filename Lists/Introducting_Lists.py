HI = ["manav","laksh","ishant","faheem","rohit","salunke"]
print(HI)
print(HI[0])
print(HI[0].title())
print(HI[-1])
message = f"My name is {HI[0].title()}"
print(message)

print("======================================================================================")


PO = ["CAR","MERCIDIS","TATA","PAGANI","FORMULA_F1"]
print(PO)
PO[0] = "Buggati"
print(PO)
PO.append("BMW")
print(PO)
PO.insert(0,"MUSTANG")
print(PO) 
del PO[3]
print(PO)

print("======================================================================================")


BIKE = ["HONDA","BMW","YAMAHA","ROYAL_ENFILLED","KTM"]
print(BIKE)
pop_BIKE = BIKE.pop()#use "-"slicing tecnique
print(BIKE)
print(pop_BIKE)
print(f"I purchased {pop_BIKE}")
O = BIKE.pop(3)
print(f"OG = {O}")

print("======================================================================================")


BIKE = ["HONDA","BMW","YAMAHA","ROYAL_ENFILLED","KTM"]
BIKE.remove("YAMAHA")
print(BIKE)

print("======================================================================================")


BIKE = ["HONDA","BMW","YAMAHA","ROYAL_ENFILLED","KTM"]
print(f"BKIE COMPANY :\n\t{BIKE}")

print("======================================================================================")


CAR = ["audi","bmw","konisegg","pagani","formula-f1","ferrai"]
CAR.sort()
print(CAR)
CAR.sort(reverse=True)
print(CAR)
print(sorted(CAR))

print("======================================================================================")


CAR = ["audi","bmw","konisegg","pagani","formula-f1","ferrai"]
CAR.reverse()
print(CAR)
print(len(CAR))

print("======================================================================================")