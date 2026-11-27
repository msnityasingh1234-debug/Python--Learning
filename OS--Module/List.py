import os
f = os.listdir("DATA")

for k in f:
    print(k)
    
print("===========================================================")

for k in f:
    print(k)
    print(os.listdir(f"DATA/{k}"))
    
print("===========================================================")

print(os.getcwd())
os.chdir("/Users")
print(os.getcwd())

# EXPLORE BY OWN