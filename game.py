from core.goblin import Goblin
from core.orc import Orc
from core.player import Player

import random

class Game:
    def start(self):
        if self.show_menu():
            a = self.player_create()
            b = self.monster_random_choose()
            self.battle(a, b)
        

    def show_menu(self):
        x = input("Do you want to play, bro? : Enter yes or no:\n")
        if x == "yes":
            return True
            # self.battle()
        else:

            print("Your loss")
            return False 


    def player_create(self):
        return Player(input('Please Enter Your Name:\n'))




        
    def monster_random_choose(self):
        a = random.choice(['goblin', 'orc'])
        if a == 'goblin':
            self.goblin = Goblin()
            return self.goblin
        else:
            self.orc = Orc()
            return self.orc




    def battle(self, player, monster ):
        player_i = self.roll_dice(6) + player.speed
        monste = self.roll_dice(6) + monster.speed
        if player_i >= monste:
             turn = player
        else:
             turn = monster
        while player.hp > 0 and monster.hp > 0:
            if isinstance(turn, Player):
                turn.attack(monster)
                turn = monster
                print(f"{player.name} was reduced to a living monster.:{monster.hp}")
            else:
                turn.attack(player)
                turn = player
                print(f"{monster.name} was reduced to a my :{player.hp} ")
        if player.hp > 0:
            print(f"{player.name} is won")
        else:    
            print(f"{monster.name} is won")
        




    def roll_dice(self, sides):
        return random.randint(1, sides)



