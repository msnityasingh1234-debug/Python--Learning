count=1      #variable
while count <= 5:  #loop
    print("HELLO")
    count += 1

print("======================================================================================")

count2=1
while count2 <= 5:
    print(count2)
    count2 += 1
print("LOOP ENDED")

print("======================================================================================")

count3=5
while count3 >= 1:
    print(count3)
    count3 -= 1

print("======================================================================================")

#TRAVERSE 
nums = [12,32,45,67,89,10,90,89,78,67,45,34,23,22]
x = 0
while x < len(nums):
    print(nums[x])
    x += 1

print("======================================================================================")

tup = (1,4,9,16,25,36,49,64,81,100)
x = 4
i = 0
while i < len(tup):
    if(tup[i] == x):
        print("FOUNDED AT",i)
    else:
        print("WAIT")
    i += 1

print("======================================================================================")

#BREAK
e = 1
while e <= 5:
    print(e)
    if(e == 3):
        break
    e += 1

print("======================================================================================")

#CONTINUE
r = 1
while r <= 10:
    if(r == 8):
        r += 1
        continue
    print(r)
    r += 1

print("======================================================================================")

mo = 1
while mo <= 10:
    print(mo)
    mo += 1
    if mo == 9:
        break

print("======================================================================================")

number = 0
while number < 10:
    number += 1
    if number % 2 == 0:
        continue
    print(number)

print("======================================================================================")

uncomfirmed = ["manav","salunke","faheem"]
confirmed = []
while uncomfirmed:
    current = uncomfirmed.pop()
    print(f"Verify Users  : {current.title()}")
    confirmed.append(current)

print("\nThe current users are:")
for el in confirmed:
    print(el.title())

print("======================================================================================")

pets = ['dog', 'cat', 'dog', 'goldfish', 'cat', 'rabbit', 'cat']
print(pets)
while 'cat' in pets:
    pets.remove('cat')
print(pets)

print("======================================================================================")

responses = {}
while True:
    name = input("\nWhat is your name : ")
    response = input("Which mountain you want to climb : ")
    responses[name] = response

    Q = input("Would you ready for climb mountain (yes/no) : ")
    if Q == "yes":
        break
print("\n-----POLL COMPLETED-----")
for name,response in responses.items():
    print(f"{name.title()} is now going for mountain climbing of mountain {response.title()}.")

print("======================================================================================")

op= 9
nm= 1
mk= 1
while mk <= op:
    nm *= mk 
    mk += 1
print("totals sum",nm)

print("======================================================================================")

#FOR LOOP USED FOR WRITE A INDEX ELEMENT IN WITHOUT INDEX
list=[1,2,3,4,5]
for el in list:
    print(el)
print("looop ended")

print("======================================================================================")

str="MANAV SINGH"
for el in str:
    print(el)
print("looop ended")

print("======================================================================================")

lid=(1,6,9,0,5,5,0,0,9)
for el in lid:
    print(el)
else:#USE WHEN WE WANT WHEN LOOP IS END AT THE LAST AND THEN WRITE THIS
    print("ENDED")

for el in lid:
    if(el == 5):
        print("founded")
        break
    print(el)

print("======================================================================================")

print(range(5))

print("======================================================================================")

seq=range(5)
for el in seq:
    print(el)

print("======================================================================================")

for el in range(10):
    print(el)

print("======================================================================================")

for el in range(2,10):#means (start,stop,step[increase])
    print(el)

print("======================================================================================")

for el in range(2,10,2):#means (start,stop,step[increase])
    print(el)

print("======================================================================================")

for el in list:
    pass#use for leave the loops empty

print("======================================================================================")

p = 5
n = 1
for el in range(1,p+1):#range=1,2,3,4,5
    n *= el #1*1*2*3*4*5
print("totals sum",n)

print("======================================================================================")

for el in range(1,4):
    for ell in range(1,4):
        print(f"{el},{ell}")

print("==================================[{(WITH INPUTS)}]====================================================")

#promt = "\nTell me something i will repeat it"
#promt += "\nEnter quit or ok : "
#message = ""
#while message != "quit":
#    print(input(promt))
#    if message != "quit":
#        print(message)

print("======================================================================================")

#prompt = "\nTell me something, and I will repeat it back to you:"
#prompt += "\nEnter 'quit' to end the program. "

#message = ""
#while message != 'quit':
#    message = input(prompt)
#    print(message)

print("======================================================================================")

#prompt = "\nTell me something, and I will repeat it back to you:"
#prompt += "\nEnter 'quit' to end the program. "
#active = True 
#while active:
#    message = input(prompt)
#
#    if message == "quit":
#        active = False
#    else:
#        print(message)