from abc import ABC, abstractmethod


class Champion(ABC):

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100


    @abstractmethod
    def calculate_skill_damage(self):
        pass


    def get_combat_power(self):
        return int(
            self.base_hp + self.calculate_skill_damage() * 1.5
        )


    def __add__(self, other):

        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented


    def __gt__(self, other):

        return (
            self.get_combat_power()
            >
            other.get_combat_power()
        )



class Warrior(Champion):

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus


    def calculate_skill_damage(self):

        return (
            self.base_atk * 2
            +
            self.shield_bonus
        )


    def get_type(self):
        return "Warrior"


    def get_extra(self):

        return f"Armor: {self.shield_bonus}"



class Mage(Champion):

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power


    def calculate_skill_damage(self):

        return self.base_atk * self.ability_power


    def get_type(self):

        return "Mage"


    def get_extra(self):

        return f"Mana: {self.ability_power * 100}"



champion_pool = [

    Warrior(
        "WAR01",
        "Rikkei Knight",
        1200,
        300,
        150
    ),

    Warrior(
        "WAR02",
        "Steel Guardian",
        1500,
        250,
        200
    ),

    Mage(
        "MAG01",
        "Rikkei Wizard",
        800,
        500,
        2
    )

]



def find_champion(champion_id):

    for c in champion_pool:

        if c.champion_id == champion_id:
            return c

    return None



def show_pool():

    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    for c in champion_pool:

        print(
            f"{c.champion_id:7} | "
            f"{c.name:18} | "
            f"{c.get_type():8} | "
            f"HP:{c.base_hp:4} | "
            f"ATK:{c.base_atk:4} | "
            f"{c.get_extra():15} | "
            f"Power:{c.get_combat_power()}"
        )



def add_champion():

    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")

    champion_id = input("Nhập mã tướng: ")

    if find_champion(champion_id):

        print("Mã tướng đã tồn tại!")

        return


    name = input("Nhập tên tướng: ")

    hp = int(input("Nhập HP: "))

    atk = int(input("Nhập ATK: "))


    if choice == "1":

        armor = int(input("Nhập Armor: "))

        champion_pool.append(
            Warrior(
                champion_id,
                name,
                hp,
                atk,
                armor
            )
        )


    elif choice == "2":

        mana = float(input("Nhập Mana: "))

        champion_pool.append(
            Mage(
                champion_id,
                name,
                hp,
                atk,
                mana / 100
            )
        )


    else:

        print("Hệ không hợp lệ")

        return


    print("Thêm tướng thành công!")



def compare():

    a = input("Nhập mã tướng thứ nhất: ")
    b = input("Nhập mã tướng thứ hai: ")


    c1 = find_champion(a)
    c2 = find_champion(b)


    if not c1:

        print(f"Mã tướng {a} không hợp lệ, bỏ qua!")

        return


    if not c2:

        print(f"Mã tướng {b} không hợp lệ, bỏ qua!")

        return


    if c1 > c2:

        print(
            f"{c1.name} mạnh hơn {c2.name}"
        )

    else:

        print(
            f"{c2.name} mạnh hơn {c1.name}"
        )



def team_power():

    data = input(
        "Nhập mã tướng cách nhau bằng dấu phẩy: "
    )


    total = 0


    for code in data.split(","):

        code = code.strip()

        champ = find_champion(code)


        if champ:

            print(
                f"{champ.champion_id} - "
                f"{champ.name} | "
                f"{champ.get_combat_power()}"
            )

            total += champ


        else:

            print(
                f"Mã tướng {code} không hợp lệ, bỏ qua!"
            )


    print(
        f"Tổng chiến lực đội hình: {total}"
    )



while True:

    print(
        """
===== RIKKEI RPG =====
1. Xem bể tướng
2. Thêm tướng
3. So sánh tướng
4. Tính chiến lực đội hình
5. Thoát
"""
    )


    choice = input("Chọn: ")


    if choice == "1":

        show_pool()


    elif choice == "2":

        add_champion()


    elif choice == "3":

        compare()


    elif choice == "4":

        team_power()


    elif choice == "5":

        print(
            "Cảm ơn bạn đã sử dụng Rikkei RPG"
        )

        break