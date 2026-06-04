def delet(all, cut):
    """Функция в которой мы получаем новый поток без части что вырезал пользователь (cut) и возвращаем данный список"""
    spis = set(all).symmetric_difference(cut)
    spis = list(spis)
    return spis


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

choice = int(input("Введите что убрать из потокового значения (1 - буквы, 2 - числа, 3 - доп.символы):")) #ввод пользователя
print(f"В списке данных: {data}")
if choice == 1:
    #убираем буквы
    print(f"Мы убрали буквы {letters}")
    print(f"Получилось: {delet(split_data, letters)}")
if choice == 2:
    # убираем числа
    print(f"Мы убрали буквы {numbers}")
    print(f"Получилось: {delet(split_data, numbers)}")
if choice == 3:
    # убираем доп.символы
    print(f"Мы убрали буквы {other}")
    print(f"Получилось: {delet(split_data, other)}")