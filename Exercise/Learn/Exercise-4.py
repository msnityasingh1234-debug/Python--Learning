def code(text):
    letter = "abcdefghijklmnopqrstuvwxyz"
    symbol = "1234567890!@#$%^&*()_+-=?/>"
    table = str.maketrans(letter, symbol[:26])
    return text.lower().translate(table)

c = input("ENTER THE MESSAGE : ")
cp = code(c)
print(cp)
