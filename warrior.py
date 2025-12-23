import random


# Класс для воина
class Warrior:
    def __init__(self, name):
        self.name = name  # Имя воина
        self.health = 100  # Очки здоровья
        self.armor =40 # Очки брони
        self.stamina = 80# Очки выносливости
        self.is_alive = True  # Жив ли воин

    # Метод для атаки
    def attack(self):
        if self.stamina >= 10:  # Если есть выносливость
            self.stamina -= 10  # Тратим выносливость на атаку
            print(f"{self.name} атакует! (Выносливость: {self.stamina})")
            return True
        else:  # Если выносливости мало
            print(f"{self.name} устал и атакует слабо! (Выносливость: {self.stamina})")
            return False  # Возвращаем False для слабой атаки

    # Метод для защиты
    def defend(self):
        print(f"{self.name} защищается!")
        return True

    # Метод для получения урона
    def take_damage(self, health_damage, armor_damage=0):
        # Сначала повреждаем броню
        if self.armor > 0 and armor_damage > 0:
            self.armor -= armor_damage
            if self.armor < 0:
                self.armor = 0
            print(f"  {self.name} теряет {armor_damage} брони. Броня теперь: {self.armor}")

        # Затем здоровье
        if health_damage > 0:
            self.health -= health_damage
            if self.health < 0:
                self.health = 0
            print(f"  {self.name} теряет {health_damage} здоровья. Здоровье теперь: {self.health}")

            # Проверяем, жив ли еще
            if self.health <= 10 and self.health > 0:
                print(f"\n{self.name} тяжело ранен! Здоровье: {self.health}")
                self.is_alive = False
                return "wounded"
            elif self.health <= 0:
                print(f"\n{self.name} погиб! ☠️")
                self.is_alive = False
                return "dead"

        return "alive"

    # Проверка состояния воина
    def check_status(self):
        print(f"{self.name}: Здоровье={self.health}, Броня={self.armor}, Выносливость={self.stamina}")
        return self.is_alive


# Функция для симуляции боя
def gladiator_fight():
    print("=== ГЛАДИАТОРСКИЙ БОЙ ===")
    print("Создаем воинов...\n")

    # Создаем двух воинов
    warrior1 = Warrior("Спартак")
    warrior2 = Warrior("Максимус")

    round_number = 1  # Номер раунда

    # Главный цикл боя
    while True:
        print(f"\n{'=' * 40}")
        print(f"РАУНД {round_number}")
        print(f"{'=' * 40}")

        # Показываем состояние воинов
        warrior1.check_status()
        warrior2.check_status()
        print()

        # Решаем, что будут делать воины
        # Случайный выбор: 0 - защита, 1 - атака
        action1 = random.choice(["defend", "attack"])
        action2 = random.choice(["defend", "attack"])

        # Воин 1 делает действие
        if action1 == "attack":
            attack1 = warrior1.attack()
        else:
            warrior1.defend()
            attack1 = False

        # Воин 2 делает действие
        if action2 == "attack":
            attack2 = warrior2.attack()
        else:
            warrior2.defend()
            attack2 = False

        print()

        # Проверяем все возможные комбинации действий

        # 1. Оба атакуют
        if attack1 and attack2:
            print("Оба воина атакуют!")
            # Оба получают урон
            damage1 = random.randint(10, 30)
            damage2 = random.randint(10, 30)

            # Если у кого-то мало выносливости, урон меньше
            if warrior1.stamina <= 20:
                damage2 = random.randint(0, 10)
                print(f"  {warrior1.name} устал и наносит слабый урон: {damage2}")

            if warrior2.stamina <= 20:
                damage1 = random.randint(0, 10)
                print(f"  {warrior2.name} устал и наносит слабый урон: {damage1}")

            result1 = warrior1.take_damage(damage1)
            result2 = warrior2.take_damage(damage2)

        # 2. Первый атакует, второй защищается
        elif attack1 and not attack2:
            print(f"{warrior1.name} атакует, {warrior2.name} защищается!")

            if warrior2.armor > 0:
                # Если есть броня, теряем и здоровье и броню
                health_damage = random.randint(0, 20)
                armor_damage = random.randint(0, 10)
            else:
                # Если брони нет, теряем только здоровье
                health_damage = random.randint(10, 30)
                armor_damage = 0
                print(f"  У {warrior2.name} закончилась броня!")

            # Если у атакующего мало выносливости, урон меньше
            if warrior1.stamina <= 20:
                health_damage = random.randint(0, 10)
                print(f"  {warrior1.name} устал и наносит слабый урон: {health_damage}")

            result2 = warrior2.take_damage(health_damage, armor_damage)
            result1 = "alive"  # Атакующий не получает урон

        # 3. Первый защищается, второй атакует
        elif not attack1 and attack2:
            print(f"{warrior1.name} защищается, {warrior2.name} атакует!")

            if warrior1.armor > 0:
                # Если есть броня, теряем и здоровье и броню
                health_damage = random.randint(0, 20)
                armor_damage = random.randint(0, 10)
            else:
                # Если брони нет, теряем только здоровье
                health_damage = random.randint(10, 30)
                armor_damage = 0
                print(f"  У {warrior1.name} закончилась броня!")

            # Если у атакующего мало выносливости, урон меньше
            if warrior2.stamina <= 20:
                health_damage = random.randint(0, 10)
                print(f"  {warrior2.name} устал и наносит слабый урон: {health_damage}")

            result1 = warrior1.take_damage(health_damage, armor_damage)
            result2 = "alive"  # Атакующий не получает урон

        # 4. Оба защищаются
        else:
            print("Оба воина защищаются. Никто не пострадал!")
            result1 = "alive"
            result2 = "alive"

        # Проверяем, закончился ли бой
        if result1 == "wounded" or result2 == "wounded":
            # Определяем, кто ранен
            wounded_warrior = warrior1 if result1 == "wounded" else warrior2
            winner = warrior2 if result1 == "wounded" else warrior1

            print(f"\n{'=' * 50}")
            print(f"БОЙ ОКОНЧЕН! {wounded_warrior.name} тяжело ранен!")
            print(f"{winner.name} победил!")
            print(f"{'=' * 50}")

            # Спрашиваем у пользователя - убить или пощадить
            print(f"\n{winner.name} смотрит на императора...")
            print("Император, каков будет ваш вердикт?")

            while True:
                try:
                    choice = input("Введите '1' - убить (pollice verso) или '2' - пощадить (pollice recto): ")
                    if choice == "1":
                        print(f"\nИмператор показывает большой палец вниз... POLLICE VERSE!")
                        print(f"{winner.name} убивает {wounded_warrior.name} ☠️")
                        wounded_warrior.health = 0
                    elif choice == "2":
                        print(f"\nИмператор показывает большой палец вверх... POLLICE RECTO!")
                        print(f"{winner.name} щадит {wounded_warrior.name} ❤️")
                        wounded_warrior.health = 10  # Оставляем в живых с 10 HP
                    else:
                        print("Пожалуйста, введите 1 или 2")
                        continue
                    break
                except:
                    print("Произошла ошибка, попробуйте еще раз")

            break

        elif result1 == "dead" or result2 == "dead":
            # Если кто-то умер сразу
            dead_warrior = warrior1 if result1 == "dead" else warrior2
            winner = warrior2 if result1 == "dead" else warrior1

            print(f"\n{'=' * 50}")
            print(f"БОЙ ОКОНЧЕН! {dead_warrior.name} погиб!")
            print(f"{winner.name} победил!")
            print(f"{'=' * 50}")
            break

        # Переходим к следующему раунду
        round_number += 1


    print("\n=== КОНЕЦ БОЯ ===")
    print("Итоговое состояние воинов:")
    warrior1.check_status()
    warrior2.check_status()


# Запускаем бой
if __name__ == "__main__":
    gladiator_fight()