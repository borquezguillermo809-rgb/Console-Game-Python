import random


class Player:
    def __init__(self, name):
        self.name = name,
        self.health = 100
        self.level = 1
        self.experience = 0
        
    def Attack(self):
        return random.randint(10,20) + self.level
    
    def Recive_Damage(self,damage):
        self.health -= damage
        if (self.health) <= 0:
            print(f"{self.name} Game Over !!")
        else:
            print(f"You have {self.health}  health point...")    
            
    def   Gain_experience(self, experience):
        self.experience += experience
        if self.experience >= 100:
            self.level += 1
            self.experience = 0
            print(f"{self.name} Level up!! to {self.level}")
        