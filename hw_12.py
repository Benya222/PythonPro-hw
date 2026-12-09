import multiprocessing
from random import choices
import time

big_list = choices(range(-100, 1000), k= 10000000)



def counter(big_list):
    filtred = filter(lambda n: n > 0 and n % 2 == 0, big_list)
    print("Sum: "+ str(sum(filtred))) 


if __name__ == "__main__":
    processes = []

    start_time = time.time()
    peice = len(big_list) // 4
    for num in range(4):
        start = num * peice
        end = start + peice 
        p = multiprocessing.Process(target=counter, args=[big_list[start:end]])
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    print("Multiprocessing time: "+str(time.time() - start_time))

    start_time = time.time()
    counter(big_list)
    print("Normal time: "+str(time.time() - start_time))        







 

