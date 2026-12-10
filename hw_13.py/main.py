import re
import time
import threading



def find_word_data(num):
    with open(f"./text_{num}.txt", "r", encoding="utf-8") as file:
        content = file.read()
        data_words = re.findall("[d|D]ata", content)
        print(f"{num}. Amount of data-words: {len(data_words)}")



thread_1 = threading.Thread(target= find_word_data, args=[1])
thread_2 = threading.Thread(target= find_word_data, args=[2])
thread_3 = threading.Thread(target= find_word_data, args=[3])
thread_4 = threading.Thread(target= find_word_data, args=[4])

start_time = time.time()

thread_1.start()
thread_2.start()
thread_3.start()
thread_4.start()

thread_1.join()
thread_2.join()
thread_3.join()
thread_4.join()

print("Time spent(threading): "+ str(time.time() - start_time))

start_time = time.time()

find_word_data(1)
find_word_data(2)
find_word_data(3)
find_word_data(4)

print("Time spent(normal): "+ str(time.time() - start_time))
