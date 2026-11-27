def name(first, last):
    """Return a dictionary of full name."""
    person = {
        "first name": first.title(), 
        "last name": last.title()
    }
    return person

while True:
    print("\nENTER YOUR NAME (Enter 'q' to move to the next section)")
    f = input("FIRST: ")
    if f == "q":
        break
    l = input("LAST: ")
    if l == "q":
        break

    f_l_name = name(f, l)
    print(f"HELLO, {f_l_name['first name']} {f_l_name['last name']}!")

print("======================================================================================")

while True:
    print("\nENTER YOUR NAME (Enter 'q' at any time to quit)")
    
    f = input("FIRST: ")
    if f == "q":
        break
        
    l = input("LAST: ")
    if l == "q":
        break
        
    f_l_name = name(f, l)
    print(f"HELLO, {f_l_name['first name']} {f_l_name['last name']}!")

print("======================================================================================")