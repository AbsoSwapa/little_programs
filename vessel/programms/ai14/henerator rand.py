import random

#1

a = random.randint(0, 10)
b = random.randint(0, 10)
print(f"В дисапазоне от {a} до {b} рандом выбирает {random.randint(a, b)}")

#2

not_luck = 0
mid = 0
luck = 0
crit_unluck = 0
crit_luck = 0

def stat(par):
    global not_luck
    global mid
    global luck
    global crit_unluck
    global crit_luck
    if par >= 1 and par <= 5:
        if par == 1:
            crit_unluck = crit_unluck + 1
            return crit_unluck
        not_luck = not_luck + 1
        return not_luck
    if par >= 6 and par <= 14:
        mid = mid + 1
        return mid
    if par >= 15 and par <= 20:
        if par == 20:
            crit_luck = crit_luck + 1
            return crit_luck
        luck = luck + 1
        return luck

def numbers():
    for i in range(10):
        dice = random.randint(1, 20)
        stat(dice)

numbers()

print(f"От 1 до 5 выпало: {not_luck} раз")
print("------------------------------------")
print(f"От 6 до 14 выпало: {mid} раз")
print("------------------------------------")
print(f"От 15 до 20 выпало: {luck} раз")
print("------------------------------------")
print(f"Из них {crit_luck} критической удачи и {crit_unluck} критической неудачи")