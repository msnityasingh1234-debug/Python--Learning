import os 

for i in range(100):
    os.rename(f"DATA/DAY{i+1}" , f"DATA/TUTORIAL-{i+1}")