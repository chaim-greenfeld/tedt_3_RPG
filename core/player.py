import random

class Player:
    def __init__(self, name ):
        self.name = name
        self.hp = 50
        self.speed = random.randint(5, 10)
        self.power = random.randint(5, 10)
        self.armor_rating = random.randint(5, 15)
        self.profession = random.choice(["fighter", "cure"])
        if self.profession == 'cure':
            self.hp += 10

    def speak(self):
        print(self.name)

    def attack(self, monster):
        the_Happy_Beginner = self.speed + random.randint(1, 20)
        if the_Happy_Beginner > monster.armor_rating:
            damage_power = self.power + random.randint(1, 6)
            monster.hp -= damage_power
        return monster.hp

     

























    