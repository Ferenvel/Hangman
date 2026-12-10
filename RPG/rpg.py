import entities
import random

def enemy_decision():
    return random.randint(1,2)

def get_enemy():
    enemies = (entities.slime, entities.goblin)
    return random.choice(enemies)

def divider():
    print("====================================")

def log(pname, player, enemy, ename, action):
    if action == "pspeed":
        print(f"{pname}'s speed is greater!")
    elif action == "espeed":
        print(f"{ename}'s speed is greater!")
    elif action == "pattack":
        print(f"{pname} attacks!")
    elif action == "eattack":
        print(f"{ename} attacks!")
    elif action == "phealth":
        print(f"{pname}'s Health: {player.health}")
    elif action == "ehealth":
        print(f"{ename}'s Health: {enemy.health}")
    elif action == "pdefup":
        print(f"{pname}'s Defense increases!")
    elif action == "edefup":
        print(f"{ename}'s Defense increases!")
    elif action == "pdef":
        print(f"{pname}'s Defense: {player.defense}")
    elif action == "edef":
        print(f"{ename}'s Defense: {enemy.defense}")
    



def round(pname, player, enemy, ename):
    aod = input("Would you like to Attack or Defend? (A / D): ").upper()
    if aod == "A":
        print(f"{pname} chose to attack.")
        divider()
        if player.speed > enemy.speed:
            log("pspeed")
            log("pattack")
            player.attack(enemy)
            log("ehealth")
            divider()           
            if enemy_decision() == 1:
                print("Enemy chose to attack!")
                divider()               
                log("eattack")
                enemy.attack(player) 
                log("phealth")  
                divider()            
            elif enemy_decision() == 2:
                print("Enemy chose to defend")
                divider()
                log("edefup")
                enemy.increase_defense()
                print("")
        else:
            log("espeed")
            if enemy_decision() == 1:
                log("eattack")
                enemy.attack(player)
                log("phealth")
                divider()
                log("pattack")
                divider()
                player.attack(enemy)
            elif enemy_decision() == 2:
                log("edefup")
                divider()
                enemy.increase_defense()
                log("pattack")
                divider()
                player.attack(enemy)               
    elif aod == "D":
        print(f"{pname} chose to defend.")
        divider()
        if player.speed > enemy.speed:
            log("pspeed")
            log("pdefup")
            player.increase_defense()
            log("pdef")
            divider()
            if enemy_decision() == 1:
                log("eattack")
                enemy.attack(player)
                log("phealth")
                divider()
            elif enemy_decision() == 2:
                log("edefup")
                divider()
                enemy.increase_defense()
        else:
            if enemy_decision() == 1:
                log("eattack")
                enemy.attack(player)
                log("phealth")
                divider()
                log("pdefup")
                player.increase_defense()
                log("pdef")
                divider()
            elif enemy_decision() == 2:
                print("Enemy's defense increases!")
                divider()
                enemy.increase_defense()
                log("pdefup")
                player.increase_defense()
                log("pdef")
                divider()
        
        
def main():
    while True:
        pname = input("Enter player name: ")
        if pname.isalpha():
            break
    player = entities.player
    enemy = get_enemy()
    ename = enemy.name

    while True:
        if player.health <= 0:
            print("GAME OVER!")
            break
        round(pname, player, enemy, ename)
        if enemy.health <= 0:
            print("ENEMY DEFEATED - YOU WIN!")
            break
main()
        
