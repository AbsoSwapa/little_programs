import random
from itertools import tee, chain

#ленивые функции

#1

# lazy = (x * x for x in range(100000))
#
# for _ in range(random.randint(0, 10)):
#     print(next(lazy))

#2

def get_iteration(iterable):
    it1, it2, it3 = tee(iterable, 3)

    next(it3, None)
    it2 = chain([None], it2)

    return zip(it1, it2, it3)

def my_generator():
    for i in range(1, 6):
        yield i * 10

for prev, current, next_val in get_iteration(my_generator()):
    print(f"Пред: {current} | Тек: {prev} | След: {next_val}")

