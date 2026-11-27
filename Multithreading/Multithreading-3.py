import threading
import time
from concurrent.futures import ThreadPoolExecutor
from Multithreading import d

def pool():
    with ThreadPoolExecutor() as executor:
        l = [4,3,2]
        re = executor.map(d,l)
        for result in re:
            print(result)

pool()