import random
from Class.player import Player
from Class.enemy import Enemy


def main():

    playerName = input(" Please Choise you Player Name... ")

    player = Player(playerName)

    enemies = [
        Enemy("King Alien", 50, 20),
        Enemy("Nefhisto", 60, 40),
        Enemy("Killer Boy", 30, 10),
    ]
    
    lastEnemye = []
    print("Good Luck In this new Adventure....")
    
    
    while enemies:
        actualEnemy = random.choice(enemies)
        if actualEnemy in lastEnemye:
            continue
        print(f" The next figth is with {actualEnemy.name}")
        
        while actualEnemy.hp > 0:
            action = input("Please choise: Attack / Left _______  ").lower()
            
            if action == "attack":
                playerDamage = player.Attack()
                print(f"Attack Succes, {playerDamage}  Damage")
                actualEnemy.Recive_Damage(playerDamage)
                
                if actualEnemy.hp > 0:
                    enemyDamage = actualEnemy.Attack()
                    print(f"{actualEnemy.name} caused you {enemyDamage} damage")
                    player.Recive_Damage(enemyDamage)
                
            elif action == "left":
                print("You decided to left this time")   
                break
        
        if  player.health < 0:
            print("You Lose this time ! ")
            break
        
        
        if actualEnemy.hp <= 0:
            lastEnemye.append(actualEnemy)
            enemies.remove(actualEnemy)
        
        player.Gain_experience(20)
        
        continuee = input("Do you want to continue exploring? yes / not______ ")
        
        if continuee != "yes":
            print(" Thank you for playing Galactic Battles ")
            break     
        
    if not enemies:
        print("Congratulations, you have defeated all the enemies")

if __name__ == "__main__":
    main() #    This ensures that we can run the file from the main program.          
