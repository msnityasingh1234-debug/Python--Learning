import threading
import time
from concurrent.futures import ThreadPoolExecutor
from Multithreading import d

def pool():
    with ThreadPoolExecutor() as executor:
        future4 = executor.submit(d,4)
        print(future4.result())
        
        future3 = executor.submit(d,4)
        print(future3.result())
        
        future2 = executor.submit(d,4)
        print(future2.result())
        
pool()