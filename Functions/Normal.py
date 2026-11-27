def greet_user():
    """Display a simple greeting"""
    print("HI")
greet_user()

print("======================================================================================")

def name(username):
    """Dispaly a simple greeting"""
    print("HI " + username.title() + "!")
name("manav")

print("======================================================================================")

def animal(type,name):
    """Animal information"""
    print("I have a " + type + ".")
    print("My " + type + "'s name is " + name)
animal("Dog","Op")

print("======================================================================================")

def animal(type,name = "Rocky"):
    """Animal information"""
    print("I have a " + type + ".")
    print("My " + type + "'s name is " + name)
animal(type = "Dog")

print("======================================================================================")

def animal(type,name = "Rocky"):
    """Animal information"""
    print("I have a " + type + ".")
    print("My " + type + "'s name is " + name)
animal("Dog")

print("======================================================================================")

def name(first,last):
    """Return a full name"""
    full_name = first + last
    return full_name.title()
god = name("manav ","singh")
print(god)

print("======================================================================================")

def name(first,middle,last):
    """Return a name"""
    full = first + middle + last
    return full.title()
god = name("manav ","singh ","GOAT")
print(god)

print("======================================================================================")
def name(first,last):
    """Return a dictorny"""
    person  = {"first name" : first.title() , "last name" : last.title()}
    return person
KO = name("manav","singh")
print(KO)

print("======================================================================================")