import time
import threading
import math


factorial_chunks = []

def calculate_factorial(end, start=1):
    result = 1
    for n in range(start, (end+1)):
        result *= n

    factorial_chunks.append(result)
    return result


big_number = 180

peice = big_number // 3


threads = []



start_time = time.time()

for i in range(3):
    start = (i * peice) + 1
    end = start + (peice - 1)

    thread = threading.Thread(target= calculate_factorial, args= [end, start])
    threads.append(thread)
    thread.start()

for t in threads:
    t.join()

print("Result: "+ str(math.prod(factorial_chunks)))

print("Time spent(threading): " + str(time.time() - start_time))


start_time = time.time()


print("Result: "+str(calculate_factorial(big_number)))
print("Time spent(normal): ", time.time() - start_time)
