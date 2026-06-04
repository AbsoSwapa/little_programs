def check(let, num, oth):
    """Функция в которой мы узнаем что из букв (let), цифр (num) и доп.символов (oth) больше чем другого"""
    if len(let) > len(num) and len(let) > len(oth):
        print(f"Буквы преобладают {let}")
    if len(num) > len(let) and len(num) > len(oth):
        print(f"Числа преобладают {num}")
    if len(oth) > len(num) and len(oth) > len(let):
        print(f"Доп.символы преобладают {oth}")

with open("effir.txt", "r") as eff:
    data = eff.read() #читаем файл

    split_data = list(data) #делим данные на символы

    letters = list(filter(str.isalpha, split_data)) #находим буквы
    numbers = [item for item in split_data if item.isdigit()] #находим цифры

    notThat = []
    for signs in split_data:
        if signs in letters or signs in numbers:
            notThat.append(signs) #находим все кроме других символов
    symeter = set(split_data).symmetric_difference(notThat) #находим другие символы
    other = list(symeter) #добавляем другие символы в список

print(f"В списке данных: {data}")

check(letters, numbers, other)