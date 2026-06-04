import random
for tryes in range(1, 6):
    print(f"\n---Попытка: {tryes}")
    print(f"Резистор {'Да' if random.randint(1, 100) <=50 else 'Нет'}")
    print(f"Нормальный {'Да' if random.randint(1, 100) <= 70 else 'Нет'}")
    print(f"Выше {'Да' if random.randint(1, 100) <= 50 else 'Нет'}")
    print(f"Удача {'Да' if random.randint(1, 100) <= 20 else 'Нет'}")