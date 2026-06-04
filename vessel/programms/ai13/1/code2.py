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

choice = int(input("Введите что вы хотите узнать из потока (1 только буквы, 2 только цифры, 3 только доп.символы, 4 все): "))

print(f"В списке данных: {data} у нас есть: ")
if choice == 1 or choice == 4:
    print(f"Буквы: {letters}")
if choice == 2 or choice == 4:
    print(f"Числа {numbers}")
if choice == 3 or choice == 4:
    print(f"Доп символы {other}")