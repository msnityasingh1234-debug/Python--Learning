x = 3
match x:
    case 0:
        print("ZERO")
    case 3 :
        print("Three")
    case _:
        print(x," unknown")

print("======================================================================================")

x= int(input("Take a number : "))
match x:
   case 0 : 
       print("ZERO")
   case 4 : 
       print("FOUR")
   case _ : 
       print(x)

print("======================================================================================")

x = int(input("ENTER NUMBER : "))
match x:
   case _ if x!=90:
       print("NOT 90")
   case _ if  x!= 20:
       print("NOT 80")

print("======================================================================================")