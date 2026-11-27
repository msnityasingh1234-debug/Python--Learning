import os 

if(not os.path.exists("DATA")):
    os.mkdir("DATA")

for i in range(100):
    os.mkdir(f"DATA/DAY{i+1}")