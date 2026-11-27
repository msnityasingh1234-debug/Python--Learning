def name(*names):
    print("\nEnter Your Name: ")
    for el in names:
        print("-",el.title())
name("manav")
name("god","manav","salunke")

print("======================================================================================")

def name(*names):
    print("\nFRIENDS HEIGHT","16-meter")
    for el in names:
        print("-"+el)
name("manav")
name("manav","manvi","salunke")

print("======================================================================================")

def print12(unprint,complete):
    while unprint:
        current = unprint.pop()
        print("ITS NEW : ",current.title())
        complete.append(current)
def model(complete):
    print("\nMODELS: ")
    for el in complete:
        print(el.title())
unprint = ["vivo","iphone","samsung"]
complete = []
print12(unprint,complete)
model(complete)

print("======================================================================================")

def naam(name):
    for names in name:
        msg = "Hello,"+ names
        print(msg)
p = ["MANAV","FAHEEM","SALUNKE"]
naam(p)

print("======================================================================================")