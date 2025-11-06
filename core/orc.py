import random

class Orc:
    def __init__(self):
        self.name = 'Orc'
        self.hp = 50
        self.type = "orc"
        self.speed = random.randint(5, 10)
        self.power = random.randint(10, 15)
        self.armor_rating = random.randint(2, 8)
        self.weapon = random.choice(["knife", "sword", "ax"])

    def speak(self):
        print(f"The {self.type} {self.name} is angry")

    def attack(self, player):
        the_Happy_Beginner = self.speed + random.randint(1, 20)
        if the_Happy_Beginner > player.armor_rating:
            damage_power = self.power + random.randint(1, 6)
            if self.weapon == 'knife':
                damage_power *= 0.5
                player.hp -= damage_power
            elif self.weapon == 'sword':
                player.hp -= damage_power
            elif self.weapon == 'ax':
                damage_power *= 1.5
                player.hp -= damage_power
            return player.hp
        else:
            self.hp

    