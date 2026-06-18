class Character:

    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):

    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


def main():
    w1 = Warrior("Arthur", 1000, 150, 50)
    w2 = Warrior("Lancelot", 900, 180, 10)

    print(f"Chiến binh {w1.name} xuất trận!")

    match w1 > w2:
        case True:
            print(f"{w1.name} mạnh hơn {w2.name}!")
        case False:
            print(f"{w2.name} mạnh hơn hoặc hòa!")


if __name__ == "__main__":
    main()