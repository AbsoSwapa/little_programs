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

    print(f"В списке данных: {data} у нас есть: ")
    print(f"{len(letters)} букв")
    print(f"{len(numbers)} чисел")
    print(f"{len(other)} дополнительных символов")