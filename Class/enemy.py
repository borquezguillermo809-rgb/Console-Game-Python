

import random


class Enemy:
    
    def __init__(self,name,hp , damage):
        self.name = name
        self.hp = hp
        self.damage = damage
        
    def Attack(self):
        return random.randint(5,15)
    
    def Recive_Damage(self,damage):
        self.hp -= damage
        if self.hp <= 0:
            print(f" Congratulations!! You Kill {self.name}")
            return True
        else:
            print(f"The {self.name} have {self.hp}  Health point...")
        return False
    
    
    