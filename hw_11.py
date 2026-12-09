import threading
import requests
import time


def get_pokemon(id):
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{id}")
    print("Pokemon id: " + str(response.json()["id"]))


start = time.time()

thread_1 = threading.Thread(target=get_pokemon, args=[1])
thread_2 = threading.Thread(target=get_pokemon, args=[2])
thread_3 = threading.Thread(target=get_pokemon, args=[3])

thread_1.start()
thread_2.start()
thread_3.start()

thread_1.join()
thread_2.join()
thread_3.join()

print("Time spent(threading): " + str(time.time() - start))

print("========================================")

start = time.time()
get_pokemon(1)
get_pokemon(2)
get_pokemon(3)
print("Time spent(normal): " + str(time.time() - start))
