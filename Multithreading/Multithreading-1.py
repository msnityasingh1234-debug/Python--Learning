# Multithreading in Python is a mechanism that allows a program to run multiple flows 
# of execution (called threads) concurrently within a single process.
import threading
import time

def d(sec):
    print(f"Sleeping for {sec} seconds")
    time.sleep(sec)

time1 = time.perf_counter()

t1 = threading.Thread(target=d,args=[4])
t2 = threading.Thread(target=d,args=[3])
t3 = threading.Thread(target=d,args=[2])

t1.start()
t2.start()
t3.start()

#wait we everyone was not end
t1.join()
t2.join()
t3.join()

#calculate time
time2 = time.perf_counter()
print(time2 - time1)