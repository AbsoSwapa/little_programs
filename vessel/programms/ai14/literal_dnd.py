import random

class game():
    money = 10
    day = 0
    nalog = 1

    Str = random.randint(5, 18)
    Dex = random.randint(5, 18)
    Con = random.randint(5, 18)
    Int = random.randint(5, 18)
    Wis = random.randint(5, 18)
    Cha = random.randint(5, 18)
    hp = Con - 3
    stats = [Str, Dex, Int, Wis, Cha]

    user = 0

    def action(self):
        self.user = int(input("Введите чем будете заниматься сегодня: "))
        roll = 23 - self.stats[self.user-1]
        rand = random.randint(1, 20)
        if self.user == 1:
            print("Вы сражаетесь с гоблином что бы заработать золото!")
            print(f"Вам нужно выкинуть {roll} или больше")
            print(" ")
            if rand < roll:
                minus = random.randint(1, self.hp)
                self.hp = self.hp - minus
                print(f"Вы проиграли битву. У вас отнимается {minus} хп и награды вы не получаете")
                print(" ")
            else:
                plus = random.randint(1, 20)
                self.money = self.money + plus
                print(f"Вы победили! Вы получаете {plus} золотых")
                print(" ")

        if self.user == 2:
            print("Вы играете с людьми в наперстки. Пытайтесь кого нибудь оббмануть и словить как можно больше денег")
            print(f"Вам нужно выкинуть {roll} или больше")
            print(" ")
            if rand < roll:
                minus = random.randint(1, self.money)
                self.money = self.money - minus
                print(f"Вас поймали на мошеничестве и выдали штраф в {minus} золотых")
                print(" ")
            else:
                plus = random.randint(1, 20)
                self.money = self.money + plus
                print(f"Вы развели группу людей и получили {plus} золотых")
                print(" ")

        if self.user == 3:
            print("Вы ищите рессурсы или пропитание в дикой среде")
            print(f"Если вы пройдете проверку в {roll} вы восстановите хп от полученный еды. Если нет то найдете рессурсы на продажу")
            print(" ")
            if rand < roll:
                plus = random.randint(1, 10)
                self.money = self.money + plus
                print(f"Вы получили {plus} золотых за ресурсы что нашли")
                print(" ")
            else:
                plus = random.randint(1, self.hp // 2)
                self.hp = self.hp + plus
                print(f"Вы нашли ресы для восстановления хп и восстановили {plus}")
                print(" ")

        if self.user == 4:
            print("Вы пытаетесь построить временное убежище")
            print(f"Вам нужно выкинуть {roll} или больше")
            print(" ")
            if rand < roll:
                print("У вас ничего не получилось. Вы лишь потратили время")
                print(" ")
            else:
                plus = random.randint(1, self.hp)
                self.hp = self.hp + plus
                print(f"У вас получилось. Ваша маленькая лочуга восстановила вам {plus}")
                print(" ")

        if self.user == 5:
            print("Вы пытаетесь договориться что бы вам снизили налоги")
            print(f"Выкиньте {roll} или больше что бы договориться")
            print(" ")
            if rand < roll:
                print("У вас не получилось договориться")
                print(" ")
            else:
                self.nalog = self.nalog - 1
                print("У вас получилось договорится. Сегодня налог н повышается")
                print(" ")


game = game()

stt = game.stats
win = True
print("Добро пожаловать в рпг мир! Твоя задача что бы твои налоги не упали в 0 или ниже")
print(" ")
print("Твои статы:")
print(f"Сила: {stt[0]}")
print(f"Ловкость: {stt[1]}")
print(f"Интелект: {stt[2]}")
print(f"Мудрость: {stt[3]}")
print(f"Харизма: {stt[4]}")
while win == True:
    print(f"День {game.day}")
    print(f"У вас {game.hp} ХП")
    print(f"У вас {game.money} золотых")
    print(" ")

    game.action()

    if game.user != 5:
        game.money = game.money - game.nalog
    else:
        pass

    if game.day % 5 == 0:
        game.nalog = game.nalog + 1

    game.day = game.day + 1

    if game.money <= 0 or game.hp <= 0:
        win = False

print("Игра окончена")
